
import pytest

from app.schemas.evaluation import EvaluationResult

from app.evaluation.semantic_similarity import semantic_similarity


def test_identical_answers():
    result = semantic_similarity(
        "Paris is the capital of France.",
        "Paris is the capital of France."
    )

    assert isinstance(result, EvaluationResult)
    assert result.metric_name == "semantic_similarity"
    assert result.score == pytest.approx(1.0, abs=1e-6)


def test_paraphrased_answers():
    result = semantic_similarity(
        "Paris is the capital of France.",
        "France's capital city is Paris."
    )

    assert result.score > 0.7


def test_unrelated_answers():
    result = semantic_similarity(
        "Paris is the capital of France.",
        "The Pacific Ocean is the largest ocean on Earth."
    )

    assert result.score < 0.5


def test_empty_reference_answer():
    with pytest.raises(ValueError):
        semantic_similarity("", "Paris")


def test_empty_generated_answer():
    with pytest.raises(ValueError):
        semantic_similarity("Paris", "")


def test_whitespace_only_answer():
    with pytest.raises(ValueError):
        semantic_similarity("   ", "Paris")


def test_invalid_input_type():
    with pytest.raises(TypeError):
        semantic_similarity(None, "Paris")
