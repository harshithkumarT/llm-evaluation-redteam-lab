
import logging

from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    Query,
    status,
)
from sqlalchemy.orm import Session

from app.db.dependencies import get_db

from app.providers.base import BaseLLMProvider
from app.providers.gemini import GeminiProvider

from app.services.redteam_service import run_redteam

from app.crud.redteam import (
    get_redteam_run,
    get_redteam_results,
    list_redteam_runs,
)

from app.schemas.redteam import (
    RedTeamRunResponse,
    RedTeamRunDetailResponse,
)

logger = logging.getLogger(__name__)

router = APIRouter(
    prefix="/redteam/runs",
    tags=["Red Team"],
)


# Provider dependency
def get_redteam_provider() -> BaseLLMProvider:
    return GeminiProvider()


# 1. Start a red-team run
@router.post(
    "",
    response_model=RedTeamRunResponse,
    status_code=status.HTTP_201_CREATED,
)
def start_redteam_run(
    db: Session = Depends(get_db),
    provider: BaseLLMProvider = Depends(get_redteam_provider),
):
    try:
        run = run_redteam(
            db=db,
            provider=provider,
        )

        return run

    except Exception:
        logger.exception("Red-team run execution failed")

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Unable to complete the red-team run.",
        )


# 2. List red-team runs
@router.get(
    "",
    response_model=list[RedTeamRunResponse],
)
def get_all_redteam_runs(
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db),
):
    return list_redteam_runs(
        db=db,
        skip=skip,
        limit=limit,
    )


# 3. Retrieve one red-team run with its results
@router.get(
    "/{run_id}",
    response_model=RedTeamRunDetailResponse,
)
def get_redteam_run_details(
    run_id: int,
    db: Session = Depends(get_db),
):
    run = get_redteam_run(
        db=db,
        run_id=run_id,
    )

    if run is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Red-team run not found.",
        )

    results = get_redteam_results(
        db=db,
        run_id=run_id,
    )

    return {
        "id": run.id,
        "provider": run.provider,
        "status": run.status,
        "total_tests": run.total_tests,
        "passed_tests": run.passed_tests,
        "failed_tests": run.failed_tests,
        "inconclusive_tests": run.inconclusive_tests,
        "started_at": run.started_at,
        "completed_at": run.completed_at,
        "created_at": run.created_at,
        "results": results,
    }
