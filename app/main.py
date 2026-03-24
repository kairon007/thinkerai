from fastapi import FastAPI
from app.api import analyze

app = FastAPI(
    title="AI Content Intelligence Engine",
    description="Analyzes content to extract claims, stakeholders, incentives, and strategy",
    version="0.1.0",
)

app.include_router(analyze.router, prefix="/api/v1")
