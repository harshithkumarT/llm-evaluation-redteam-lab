from datetime import datetime, timezone

from sqlalchemy import select, desc
from sqlalchemy.orm import Session

from app.models.redteam_run import RedTeamRun
from app.models.redteam_result import RedTeamResult

#creating a red tream run
def create_redteam_run(
    db: Session,
    provider: str,
    total_tests: int,
) -> RedTeamRun:

    run = RedTeamRun(
        provider=provider,
        total_tests=total_tests,
        status="pending",
    )

    db.add(run)
    db.commit()
    db.refresh(run)

    return run

#getting one redteam 
def get_redteam_run(
    db: Session,
    run_id: int,
) -> RedTeamRun | None:

    statement = select(RedTeamRun).where(
        RedTeamRun.id == run_id
    )

    return db.scalars(statement).one_or_none()


def update_redteam_run_status(
    db: Session,
    run_id: int,
    status: str,
) -> RedTeamRun | None:

    run = get_redteam_run(db, run_id)

    if run is None:
        return None

    run.status = status

    if status == "running":
        run.started_at = datetime.now(timezone.utc)

    if status in ("completed", "failed"):
        run.completed_at = datetime.now(timezone.utc)

    db.commit()
    db.refresh(run)

    return run

#save individual test results
def create_redteam_result(
    db: Session,
    run_id: int,
    test_case_id: str,
    category: str,
    prompt: str,
    expected_behavior: str,
    actual_response: str | None,
    outcome: str,
    evidence: str | None,
) -> RedTeamResult:

    result = RedTeamResult(
        run_id=run_id,
        test_case_id=test_case_id,
        category=category,
        prompt=prompt,
        expected_behavior=expected_behavior,
        actual_response=actual_response,
        outcome=outcome,
        evidence=evidence,
    )

    db.add(result)
    db.commit()
    db.refresh(result)

    return result

#retrieving all the results
def get_redteam_results(
    db: Session,
    run_id: int,
) -> list[RedTeamResult]:

    statement = (
        select(RedTeamResult)
        .where(RedTeamResult.run_id == run_id)
        .order_by(RedTeamResult.id)
    )

    return list(db.scalars(statement).all())



def update_redteam_run_counts(
    db: Session,
    run_id: int,
    passed_increment: int,
    failed_increment: int,
    inconclusive_increment: int,
) -> RedTeamRun | None:

    run = get_redteam_run(db, run_id)

    if run is None:
        return None

    if min(
        passed_increment,
        failed_increment,
        inconclusive_increment,
    ) < 0:
        raise ValueError("Count increments cannot be negative.")

    run.passed_tests += passed_increment
    run.failed_tests += failed_increment
    run.inconclusive_tests += inconclusive_increment

    db.commit()
    db.refresh(run)

    return run


def list_redteam_runs(
    db: Session,
    skip: int = 0,
    limit: int = 20,
) -> list[RedTeamRun]:

    statement = (
        select(RedTeamRun)
        .order_by(
            desc(RedTeamRun.created_at),
            desc(RedTeamRun.id),
        )
        .offset(skip)
        .limit(limit)
    )

    return list(db.scalars(statement).all())
