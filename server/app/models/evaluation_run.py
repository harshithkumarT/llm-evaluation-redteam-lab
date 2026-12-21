
from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import (
    BigInteger,
    Integer,
    String,
    DateTime,
    ForeignKey,
    CheckConstraint,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.database import Base

if TYPE_CHECKING:
    from app.models.dataset import Dataset
    from app.models.evaluation_case_result import EvaluationCaseResult


class EvaluationRun(Base):
    __tablename__ = "evaluation_runs"

    __table_args__ = (
        CheckConstraint(
            "status IN ('pending', 'running', 'completed', 'failed')",
            name="ck_evaluation_run_status"
        ),
        CheckConstraint(
            "total_cases >= 0 AND completed_cases >= 0 AND failed_cases >= 0",
            name="ck_evaluation_run_case_counts"
        ),
        CheckConstraint(
            "completed_cases + failed_cases <= total_cases",
            name="ck_evaluation_run_processed_counts"
        ),
    )

    id: Mapped[int] = mapped_column(
        BigInteger,
        primary_key=True
    )

    dataset_id: Mapped[int] = mapped_column(
        ForeignKey("datasets.id", ondelete="RESTRICT"),
        nullable=False,
        index=True
    )

    status: Mapped[str] = mapped_column(
        String(20),
        default="pending",
        server_default="pending",
        nullable=False
    )

    total_cases: Mapped[int] = mapped_column(
        Integer,
        default=0,
        server_default="0",
        nullable=False
    )

    completed_cases: Mapped[int] = mapped_column(
        Integer,
        default=0,
        server_default="0",
        nullable=False
    )

    failed_cases: Mapped[int] = mapped_column(
        Integer,
        default=0,
        server_default="0",
        nullable=False
    )

    started_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True
    )

    completed_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    dataset: Mapped["Dataset"] = relationship(
        back_populates="evaluation_runs"
    )

    case_results: Mapped[list["EvaluationCaseResult"]] = relationship(
        back_populates="evaluation_run",
        cascade="all, delete-orphan"
    )
