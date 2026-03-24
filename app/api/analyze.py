from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional
from app.agents.pipeline import run_analysis

router = APIRouter(tags=["analysis"])


class AnalyzeRequest(BaseModel):
    content: str
    content_type: Optional[str] = None
    persona: str = "general_user"


class Claim(BaseModel):
    claim_text: str
    claim_type: str  # fact, opinion, prediction, causal
    confidence: str  # low, medium, high


class Stakeholder(BaseModel):
    name: str
    type: str  # company, group, individual, industry
    relationship: str  # benefits, harmed, neutral, unclear
    reasoning: str


class Incentive(BaseModel):
    stakeholder: str
    incentive_type: str  # financial, political, social, reputational, unknown
    incentive_description: str
    strength: str  # weak, moderate, strong


class Narrative(BaseModel):
    narrative_type: str  # fear-driven, hype-driven, informational, opinionated, promotional, misleading, neutral
    emotional_tone: str  # positive, negative, neutral, mixed
    persuasion_level: str  # low, medium, high


class ImpactEffect(BaseModel):
    description: str
    affected_stakeholders: list[str]
    likelihood: str  # low, medium, high


class Impact(BaseModel):
    short_term_effects: list[ImpactEffect]
    medium_term_effects: list[ImpactEffect]
    long_term_effects: list[ImpactEffect]


class SuggestedAction(BaseModel):
    title: str
    description: str
    intent: str  # inform, educate, critique, create


class AnalyzeResponse(BaseModel):
    content: dict
    claims: list[Claim]
    stakeholders: list[Stakeholder]
    incentives: list[Incentive]
    narrative: Narrative
    impact: Impact
    strategy: list[SuggestedAction]


@router.post("/analyze", response_model=AnalyzeResponse)
async def analyze_content(request: AnalyzeRequest):
    """
    Analyze content through the full multi-agent pipeline.
    """
    try:
        result = await run_analysis(
            content=request.content,
            content_type=request.content_type,
            persona=request.persona
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
