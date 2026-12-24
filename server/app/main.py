
from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware

from app.db.dependencies import get_db

from app.api.routes.datasets import router as dataset_router

from app.api.routes.test_cases import (
    router as test_case_dataset_router,
    test_case_router,
)

from app.api.routes.redteam import router as redteam_router
from app.api.routes.evaluations import router as evaluation_router

import logging

logger = logging.getLogger(__name__)


app = FastAPI(
    title="LLM Evaluation & Red-Team Lab",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Dataset APIs
app.include_router(
    dataset_router,
    prefix="/api/v1",
)

# Test case APIs nested under datasets
app.include_router(
    test_case_dataset_router,
    prefix="/api/v1",
)

# Individual test case APIs
app.include_router(
    test_case_router,
    prefix="/api/v1",
)

# Red-team APIs
app.include_router(
    redteam_router,
    prefix="/api/v1",
)

app.include_router(evaluation_router, prefix="/api/v1")

@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.get("/health/db")
def database_health(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))

        return {
            "status": "healthy",
            "database": "connected",
        }

    except SQLAlchemyError as error:
        logger.exception("Database health check failed")

        raise HTTPException(
            status_code=503,
            detail="Database connection failed",
        )
