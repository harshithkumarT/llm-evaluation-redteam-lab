
from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app.db.dependencies import get_db


app = FastAPI(
    title="LLM Evaluation & Red-Team Lab",
    version="0.1.0",
)


@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.get("/health/db")
def database_health(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))
        return {"status": "healthy", "database": "connected"}

    except SQLAlchemyError as error:
        print(f"Database connection error: {error}")
        raise HTTPException(
            status_code=503,
            detail="Database connection failed"
        )