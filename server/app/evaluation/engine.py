from app.schemas.evaluation import EvaluationResult

from  app. evaluation.exact_match import exact_match
from app.evaluation.semantic_similarity import semantic_similarity

def evaluate(reference_answer:str, generated_answer:str) -> list[EvaluationResult]:
    exact_result = exact_match(reference_answer, generated_answer)

    semilarity_result = semantic_similarity(reference_answer, generated_answer)

    results = [exact_result, semilarity_result]

    return results



if __name__ == "__main__":
    results = evaluate(
        "Paris is the capital of France.",
        "France's capital city is Paris."
    )

    for result in results:
        print(result.model_dump())