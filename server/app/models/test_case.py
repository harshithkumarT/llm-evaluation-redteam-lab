from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import BigInteger, String, Text, DateTime, ForeignKey, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import UniqueConstraint

from app.db.database import Base

if TYPE_CHECKING:
    from app.models.dataset import Dataset
    from app.models.evaluation_case_result import EvaluationCaseResult


class TestCase(Base):
    __tablename__ = "test_cases"

    __table_args__ = (
        UniqueConstraint(
            "dataset_id",
            "external_id",
            name="uq_dataset_external_id"
        ),
    )

    id: Mapped[int] = mapped_column(
        BigInteger,
        primary_key=True
    )

    dataset_id: Mapped[int] = mapped_column(
        ForeignKey("datasets.id"),
        nullable=False
    )

    external_id: Mapped[str] = mapped_column(String(50), nullable=False)

    question: Mapped[str] = mapped_column(Text, nullable=False)

    reference_answer: Mapped[str] = mapped_column(Text, nullable=False)

    context : Mapped[str | None] = mapped_column(Text, nullable = True)

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    dataset: Mapped["Dataset"] = relationship(
        back_populates="test_cases"
    )
    evaluation_results: Mapped[list["EvaluationCaseResult"]] = relationship(
        back_populates="test_case",
    )