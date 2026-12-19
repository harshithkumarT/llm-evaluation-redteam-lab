from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

from app.schemas.evaluation import EvaluationResult

model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")


def embedding_generator(reference_answer: str, generated_answer: str):
    embedding1 = model.encode(reference_answer)
    embedding2 = model.encode(generated_answer)

    return embedding1, embedding2


def calculate_similarity(embedding1, embedding2) -> float:
    cos_similarity = cosine_similarity([embedding1], [embedding2])
    return float(cos_similarity[0][0])


def semantic_similarity(
    reference_answer: str,
    generated_answer: str
) -> EvaluationResult:

    # Validate inputs
    if not isinstance(reference_answer, str) or not isinstance(generated_answer, str):
        raise TypeError("Both answers must be strings.")

    if not reference_answer.strip() or not generated_answer.strip():
        raise ValueError("Both answers must be non-empty.")

    # Generate embeddings
    embedding1, embedding2 = embedding_generator(
        reference_answer,
        generated_answer
    )

    # Calculate similarity
    score = calculate_similarity(embedding1, embedding2)

    return EvaluationResult(
        metric_name="semantic_similarity",
        score=score,
        explanation="Cosine similarity score between the generated answer and reference answer."
    )