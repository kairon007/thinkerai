import logging
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import analyze

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)

app = FastAPI(
    title="AI Content Intelligence Engine",
    description="Analyzes content to extract claims, stakeholders, incentives, and strategy",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(analyze.router, prefix="/api/v1")
