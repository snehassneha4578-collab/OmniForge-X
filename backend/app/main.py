from fastapi import FastAPI
from pydantic import BaseModel, Field

from app.impact_engine import analyze_change

app = FastAPI(
    title="OmniForge X",
    description="Cross-Domain Engineering Change Intelligence Model",
    version="0.2.0"
)


class AnalysisRequest(BaseModel):
    component: str = Field(min_length=1)
    modification: str = Field(min_length=1)
    baseline: str = ""
    constraints: str = ""


@app.get("/")
def home():
    return {
        "project": "OmniForge X",
        "version": "0.2.0",
        "message": "Engineering Intelligence API is running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "OmniForge X API"
    }


@app.post("/analyze")
def analyze_engineering_change(request: AnalysisRequest):
    return analyze_change(
        component=request.component,
        modification=request.modification,
        baseline=request.baseline,
        constraints=request.constraints,
    )
