
import logging

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.db.dependencies import get_db
from app.crud.dataset import get_dataset
from app.crud.evaluation_run import (
    get_evaluation_run,
    list_evaluation_runs,
)
from app.crud.evaluation_case_result import get_case_results
from app.providers.base import BaseLLMProvider
from app.providers.gemini import GeminiProvider
from app.schemas.evaluation import (
    EvaluationRunCreate,
    EvaluationRunResponse,
    EvaluationRunDetailResponse,
)
from app.services.evaluation_runner import run_evaluation

logger = logging.getLogger(__name__)

router = APIRouter(
    prefix="/evaluations/runs",
    tags=["Evaluations"],
)


# Provider dependency
def get_evaluation_provider() -> BaseLLMProvider:
    return GeminiProvider()


# 1. Start an evaluation run
@router.post(
    "",
    response_model=EvaluationRunResponse,
    status_code=status.HTTP_201_CREATED,
)
def start_evaluation(
    request: EvaluationRunCreate,
    db: Session = Depends(get_db),
    provider: BaseLLMProvider = Depends(get_evaluation_provider),
):
    dataset = get_dataset(db, request.dataset_id)

    if dataset is None:
        raise HTTPException(
            status_code=404,
            detail="Dataset not found.",
        )

    if not dataset.test_cases:
        raise HTTPException(
            status_code=422,
            detail="Cannot evaluate an empty dataset.",
        )

    try:
        return run_evaluation(
            db=db,
            dataset_id=request.dataset_id,
            provider=provider,
        )

    except Exception:
        logger.exception("Evaluation run failed to execute")
        raise HTTPException(
            status_code=500,
            detail="Unable to complete the evaluation run.",
        )


# 2. List evaluation runs
@router.get(
    "",
    response_model=list[EvaluationRunResponse],
)
def get_evaluation_runs(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=20, ge=1, le=100),
    db: Session = Depends(get_db),
):
    return list_evaluation_runs(
        db=db,
        skip=skip,
        limit=limit,
    )


# 3. Get one evaluation run with case results
@router.get(
    "/{run_id}",
    response_model=EvaluationRunDetailResponse,
)
def get_evaluation_run_details(
    run_id: int,
    db: Session = Depends(get_db),
):
    run = get_evaluation_run(db, run_id)

    if run is None:
        raise HTTPException(
            status_code=404,
            detail="Evaluation run not found.",
        )

    case_results = get_case_results(db, run_id)

    return {
        "id": run.id,
        "dataset_id": run.dataset_id,
        "status": run.status,
        "total_cases": run.total_cases,
        "completed_cases": run.completed_cases,
        "failed_cases": run.failed_cases,
        "started_at": run.started_at,
        "completed_at": run.completed_at,
        "created_at": run.created_at,
        "case_results": case_results,
    }
