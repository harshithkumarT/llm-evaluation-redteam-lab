from sqlalchemy.orm import Session

from app.models.dataset import Dataset
from app.models.test_case import TestCase
from app.crud.dataset import get_dataset
from app.models.evaluation_run import EvaluationRun
from app.crud.evaluation_run import create_evaluation_run as create_evaluation_run_crud
from app.providers.base import BaseLLMProvider
from app.models.evaluation_case_result import EvaluationCaseResult
from app.evaluation.engine import evaluate
from app.crud.evaluation_case_result import create_case_result
from app.crud.evaluation_run import update_evaluation_run_counts,update_evaluation_run_status

#loading all test_cases from one dataset
def load_dataset_cases(db:Session, dataset_id: int)-> tuple[Dataset, list[TestCase]] | None:

    dataset = get_dataset(db, dataset_id)

    if dataset is None :
        return None

    return dataset, list(dataset.test_cases)

# storing data into the evaluation run table
def create_evaluation_run(db:Session, dataset_id : int, total_cases: int)-> EvaluationRun:

    evaluation_data =  create_evaluation_run_crud(db, dataset_id, total_cases)

    return evaluation_data

#execute the test case and storing the answer in postgresSQL
def execute_test_case(
    db: Session,
    run_id: int,
    test_case: TestCase,
    provider: BaseLLMProvider
) -> EvaluationCaseResult:

    generated_response = None
    exact_match_score = None
    semantic_similarity_score = None
    latency_ms = None
    input_tokens = None
    output_tokens = None
    status = "completed"
    error_message = None

    try:
        # Generate response
        response = provider.generate(test_case.question)

        generated_response = response.text
        latency_ms = response.latency_ms
        input_tokens = response.input_tokens
        output_tokens = response.output_tokens

        # Evaluate response
        evaluation_results = evaluate(
            test_case.reference_answer,
            response.text
        )

        scores = {
            result.metric_name: result.score
            for result in evaluation_results
        }

        exact_match_score = scores["exact_match"]
        semantic_similarity_score = scores["semantic_similarity"]

    except Exception as error:
        status = "failed"
        error_message = str(error)

    # Persist result outside the try/except
    return create_case_result(
        db=db,
        run_id=run_id,
        test_case_id=test_case.id,
        generated_response=generated_response,
        exact_match_score=exact_match_score,
        semantic_similarity_score=semantic_similarity_score,
        latency_ms=latency_ms,
        input_tokens=input_tokens,
        output_tokens=output_tokens,
        status=status,
        error_message=error_message
    )





def finalize_run(
    db: Session,
    run_id: int,
    completed_cases: int,
    failed_cases: int,
) -> EvaluationRun:

    # Update final case counts
    counts = update_evaluation_run_counts(
        db=db,
        run_id=run_id,
        completed_increment=completed_cases,
        failed_increment=failed_cases,
    )

    # Check whether the evaluation run exists
    if counts is None:
        raise ValueError(f"Evaluation run {run_id} not found")

    # Mark the evaluation run as completed
    evaluation_run = update_evaluation_run_status(
        db=db,
        run_id=run_id,
        status="completed",
    )

    if evaluation_run is None:
        raise ValueError(f"Evaluation run {run_id} not found")

    return evaluation_run



def run_evaluation(
    db: Session,
    dataset_id: int,
    provider: BaseLLMProvider
) -> EvaluationRun:

    # 1. Load dataset and test cases
    dataset_data = load_dataset_cases(db, dataset_id)

    if dataset_data is None:
        raise ValueError(f"Dataset {dataset_id} not found")

    dataset, test_cases = dataset_data

    # 2. Validate dataset
    if not test_cases:
        raise ValueError(
            f"Dataset {dataset_id} does not contain any test cases"
        )

    # 3. Create evaluation run
    evaluation_run = create_evaluation_run(
        db=db,
        dataset_id=dataset.id,
        total_cases=len(test_cases)
    )

    run_id = evaluation_run.id

    # 4. Mark run as running
    evaluation_run = update_evaluation_run_status(
        db=db,
        run_id=run_id,
        status="running"
    )

    if evaluation_run is None:
        raise ValueError(f"Evaluation run {run_id} not found")

    # 5. Initialize counters
    completed_cases = 0
    failed_cases = 0

    try:
        # 6. Execute test cases
        for test_case in test_cases:

            result = execute_test_case(
                db=db,
                run_id=run_id,
                test_case=test_case,
                provider=provider
            )

            if result.status == "completed":
                completed_cases += 1
            else:
                failed_cases += 1

        # 7. Finalize run
        return finalize_run(
            db=db,
            run_id=run_id,
            completed_cases=completed_cases,
            failed_cases=failed_cases
        )

    except Exception:
        # Mark run as failed if an unexpected error occurs
        update_evaluation_run_status(
            db=db,
            run_id=run_id,
            status="failed"
        )
        raise