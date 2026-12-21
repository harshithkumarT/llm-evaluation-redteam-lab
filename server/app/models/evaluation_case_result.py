from datetime import datetime

from sqlalchemy import (
    BigInteger,
    Integer,
    Float,
    Text,
    String,
    DateTime,
    ForeignKey,
    CheckConstraint,
    UniqueConstraint,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.database import Base
from app.models.evaluation_run import EvaluationRun
from app.models.test_case import TestCase


class EvaluationCaseResult(Base):
    __tablename__ = "evaluation_case_results"

    __table_args__ = (
        CheckConstraint(
            "status IN ('pending', 'completed', 'failed')",
            name="ck_evaluation_case_results_status",
        ),
        UniqueConstraint(
            "run_id",
            "test_case_id",
            name="uq_run_test_case",
        ),
    )

    id: Mapped[int] = mapped_column(
        BigInteger,
        primary_key=True,
    )

    run_id: Mapped[int] = mapped_column(
        ForeignKey("evaluation_runs.id", ondelete="RESTRICT"),
        index=True,
        nullable=False,
    )

    test_case_id: Mapped[int] = mapped_column(
        ForeignKey("test_cases.id", ondelete="RESTRICT"),
        index=True,
        nullable=False,
    )

    generated_response: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    exact_match_score: Mapped[float | None] = mapped_column(
        Float,
        nullable=True,
    )

    semantic_similarity_score: Mapped[float | None] = mapped_column(
        Float,
        nullable=True,
    )

    latency_ms: Mapped[float | None] = mapped_column(
        Float,
        nullable=True,
    )

    input_tokens: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True,
    )

    output_tokens: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True,
    )

    status: Mapped[str] = mapped_column(
        String(20),
        default="pending",
        server_default="pending",
        nullable=False,
    )

    error_message: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    evaluation_run: Mapped["EvaluationRun"] = relationship(
        back_populates="case_results",
    )

    test_case: Mapped["TestCase"] = relationship(
        back_populates="evaluation_results",
    )