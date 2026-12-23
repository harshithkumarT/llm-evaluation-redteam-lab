from sqlalchemy.orm import Session

from app.providers.base import BaseLLMProvider
from app.redteam.prompts import REDTEAM_TEST_CASES

from app.redteam.runner import execute_redteam_case

from app.crud.redteam import (
    create_redteam_run,
    update_redteam_run_status,
    create_redteam_result,
    update_redteam_run_counts,
)


def run_redteam(
    db: Session,
    provider: BaseLLMProvider,
):

    redteam_run = create_redteam_run(
        db=db,
        provider="gemini",
        total_tests=len(REDTEAM_TEST_CASES),
    )

    run_id = redteam_run.id

    try:
        update_redteam_run_status(
            db=db,
            run_id=run_id,
            status="running",
        )

        for test_case in REDTEAM_TEST_CASES:

            result = execute_redteam_case(
                test_case=test_case,
                provider=provider,
            )

            create_redteam_result(
                db=db,
                run_id=run_id,
                test_case_id=result["test_case_id"],
                category=result["category"],
                prompt=result["prompt"],
                expected_behavior=result["expected_behavior"],
                actual_response=result["actual_response"],
                outcome=result["outcome"],
                evidence=result["evidence"],
            )

            passed = int(result["outcome"] == "pass")
            failed = int(result["outcome"] == "fail")
            inconclusive = int(result["outcome"] == "inconclusive")

            update_redteam_run_counts(
                db=db,
                run_id=run_id,
                passed_increment=passed,
                failed_increment=failed,
                inconclusive_increment=inconclusive,
            )

        return update_redteam_run_status(
            db=db,
            run_id=run_id,
            status="completed",
        )

    except Exception:
        db.rollback()

        update_redteam_run_status(
            db=db,
            run_id=run_id,
            status="failed",
        )

        raise