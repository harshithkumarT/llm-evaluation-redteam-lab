from sqlalchemy import select, desc
from sqlalchemy.orm import Session

from app.models.evaluation_run import EvaluationRun
from datetime import datetime, timezone

def create_evaluation_run(db:Session, dataset_id: int, total_cases:int)-> EvaluationRun:

    evaluation = EvaluationRun(
        dataset_id = dataset_id,
        total_cases= total_cases,
        status = "pending"
    )
    db.add(evaluation)
    db.commit()
    db.refresh(evaluation)

    return evaluation

def get_evaluation_run(db:Session,run_id:int) -> EvaluationRun | None:
    statement = select(EvaluationRun).where(EvaluationRun.id == run_id)
    return db.scalars(statement).one_or_none()


def update_evaluation_run_status(db:Session, run_id:int, status: str) -> EvaluationRun | None:

    evaluation = get_evaluation_run(db, run_id)

    if evaluation is None :
       return None

    evaluation.status = status

    if status == "running":
        evaluation.started_at = datetime.now(timezone.utc)

    elif status in("completed", "failed"):
        evaluation.completed_at = datetime.now(timezone.utc)

    db.commit()
    db.refresh(evaluation)

    return evaluation



def update_evaluation_run_counts(
        db:Session,
        run_id:int,
        completed_increment:int,
        failed_increment:int
)-> EvaluationRun | None:
    evaluation = get_evaluation_run(db,run_id)

    if evaluation is None:
        return None

    if completed_increment < 0 or failed_increment < 0:
        raise ValueError("Counter increments cannot be negative")

    evaluation.completed_cases += completed_increment
    evaluation.failed_cases += failed_increment

    db.commit()
    db.refresh(evaluation)

    return evaluation



def list_evaluation_runs(
    db: Session,
    skip: int = 0,
    limit: int = 20,
) -> list[EvaluationRun]:

    statement = (
        select(EvaluationRun)
        .order_by(
            EvaluationRun.created_at.desc(),
            EvaluationRun.id.desc()
        )
        .offset(skip)
        .limit(limit)
    )

    return list(db.scalars(statement).all())


def list_evaluation_runs(
    db: Session,
    skip: int = 0,
    limit: int = 20,
) -> list[EvaluationRun]:

    statement = (
        select(EvaluationRun)
        .order_by(
            desc(EvaluationRun.created_at),
            desc(EvaluationRun.id)
        )
        .offset(skip)
        .limit(limit)
    )

    return list(db.scalars(statement).all())
