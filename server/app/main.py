from fastapi import FastAPI

app = FastAPI(
    title="LLM Evaluation & Red-Team Lab",
    description="A platform to evaluate LLM responses and test their safety.",
    version="0.1.0"
)


@app.get("/")
def root():
    return {
        "message": "LLM Evaluation & Red-Team Lab API is running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }