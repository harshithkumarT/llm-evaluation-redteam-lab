from sqlalchemy.orm import Session
from sqlalchemy import select

from app.models.evaluation_case_result import EvaluationCaseResult


def create_case_result(
    db: Session,
    run_id: int,
    test_case_id: int,
    generated_response: str | None,
    exact_match_score: float | None,
    semantic_similarity_score: float | None,
    latency_ms: float | None,
    input_tokens: int | None,
    output_tokens: int | None,
    status: str,
    error_message: str | None = None,
) -> EvaluationCaseResult:

    evaluation_result = EvaluationCaseResult(
        run_id= run_id,
        test_case_id= test_case_id,
        generated_response = generated_response,
        exact_match_score = exact_match_score,
        semantic_similarity_score = semantic_similarity_score,
        latency_ms = latency_ms,
        input_tokens = input_tokens,
        output_tokens = output_tokens,
        status = status,
        error_message = error_message,
    )

    db.add(evaluation_result)
    db.commit()
    db.refresh(evaluation_result)
    return evaluation_result


def get_case_results(db:Session, run_id:int)->list[EvaluationCaseResult]:
    statement = select(EvaluationCaseResult).where(EvaluationCaseResult.run_id == run_id)

    return list(db.scalars(statement).all())


def get_case_result(db:Session, run_id:int, test_case_id: int)-> EvaluationCaseResult | None:
    statement = select(EvaluationCaseResult).where(EvaluationCaseResult.run_id == run_id, EvaluationCaseResult.test_case_id == test_case_id)

    result = db.scalars(statement).one_or_none()

    return result





def update_case_result(
    db: Session,
    run_id: int,
    test_case_id: int,
    generated_response: str | None,
    exact_match_score: float | None,
    semantic_similarity_score: float | None,
    latency_ms: float | None,
    input_tokens: int | None,
    output_tokens: int | None,
    status: str,
    error_message: str | None = None,
) -> EvaluationCaseResult | None:

    statement = select(EvaluationCaseResult).where(
        EvaluationCaseResult.run_id == run_id,
        EvaluationCaseResult.test_case_id == test_case_id
    )

    result = db.scalars(statement).one_or_none()

    if result is None:
        return None

    result.generated_response = generated_response
    result.exact_match_score = exact_match_score
    result.semantic_similarity_score = semantic_similarity_score
    result.latency_ms = latency_ms
    result.input_tokens = input_tokens
    result.output_tokens = output_tokens
    result.status = status
    result.error_message = error_message

    db.commit()
    db.refresh(result)

    return result



    
