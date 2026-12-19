from app.schemas.evaluation import EvaluationResult


def exact_match(
    reference_answer: str,
    generated_answer: str
) -> EvaluationResult:

    if not isinstance(reference_answer, str) or not isinstance(generated_answer, str):
        raise TypeError("Both answers must be strings.")

    if not reference_answer.strip() or not generated_answer.strip():
        raise ValueError("Both answers must be non-empty.")

    reference_answer = " ".join(reference_answer.casefold().split())
    generated_answer = " ".join(generated_answer.casefold().split())

    score = 1.0 if reference_answer == generated_answer else 0.0

    return EvaluationResult(
        metric_name="exact_match",
        score=score,
        explanation="Checks whether the normalized answers match exactly."
    )