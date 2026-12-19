
import pytest

from app.evaluation.engine import evaluate
from app.schemas.evaluation import EvaluationResult


def test_evaluate_returns_both_metrics():
    results = evaluate(
        "Paris is the capital of France.",
        "France's capital city is Paris."
    )

    assert len(results) == 2
    assert all(isinstance(result, EvaluationResult) for result in results)


def test_evaluate_returns_correct_metric_names():
    results = evaluate("Paris", "Paris")

    metric_names = [result.metric_name for result in results]

    assert metric_names == [
        "exact_match",
        "semantic_similarity"
    ]


def test_evaluate_identical_answers():
    results = evaluate("Paris", "Paris")

    assert results[0].score == 1.0
    assert results[1].score == pytest.approx(1.0, abs=1e-6)


def test_evaluate_empty_answer():
    with pytest.raises(ValueError):
        evaluate("", "Paris")


def test_evaluate_invalid_input():
    with pytest.raises(TypeError):
        evaluate(None, "Paris")
