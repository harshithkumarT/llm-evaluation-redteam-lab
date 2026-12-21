from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import BigInteger, String, Text, DateTime, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.database import Base
from app.models.evaluation_run import EvaluationRun

if TYPE_CHECKING:
    from app.models.test_case import TestCase
    from app.models.evaluation_run import EvaluationRun




class Dataset(Base):
    __tablename__ = "datasets"

    id: Mapped[int] = mapped_column(
        BigInteger,
        primary_key=True,
        index=True
    )

    name: Mapped[str] = mapped_column(String(150), nullable=False)

    description: Mapped[str | None] = mapped_column(Text, nullable=True)

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    test_cases: Mapped[list["TestCase"]] = relationship(
        back_populates="dataset",
        cascade="all, delete-orphan"
    )

    evaluation_runs: Mapped[list["EvaluationRun"]] = relationship(
        back_populates="dataset",
    )