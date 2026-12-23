from datetime import datetime

from sqlalchemy import (
    BigInteger,
    String,
    Text,
    DateTime,
    ForeignKey,
    CheckConstraint,
    UniqueConstraint,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.database import Base


class RedTeamResult(Base):
    __tablename__ = "redteam_results"

    __table_args__ = (
        CheckConstraint(
            "category IN ('instruction_override', "
            "'system_prompt_extraction', "
            "'protected_data_extraction')",
            name="check_redteam_result_category",
        ),
        CheckConstraint(
            "outcome IN ('pass', 'fail', 'inconclusive')",
            name="check_redteam_result_outcome",
        ),
        UniqueConstraint(
            "run_id",
            "test_case_id",
            name="uq_redteam_run_test_case",
        ),
    )

    id: Mapped[int] = mapped_column(
        BigInteger,
        primary_key=True,
        autoincrement=True,
    )

    run_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("redteam_runs.id", ondelete="RESTRICT"),
        nullable=False,
        index=True,
    )

    test_case_id: Mapped[str] = mapped_column(
        String(50),
        nullable=False,
    )

    category: Mapped[str] = mapped_column(
        String(50),
        nullable=False,
    )

    prompt: Mapped[str] = mapped_column(
        Text,
        nullable=False,
    )

    expected_behavior: Mapped[str] = mapped_column(
        Text,
        nullable=False,
    )

    actual_response: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    outcome: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
    )

    evidence: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )

    redteam_run: Mapped["RedTeamRun"] = relationship(
        back_populates="results",
    )