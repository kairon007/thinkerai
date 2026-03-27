from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel, model_validator
from typing import Optional, Union
from sqlalchemy.ext.asyncio import AsyncSession
from app.agents.pipeline import run_analysis
from app.dependencies import get_current_user
from app.models.user import User
from app.database import get_db
from app.services.rate_limiter import check_and_consume_quota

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


class IncentiveGroup(BaseModel):
    stakeholder_name: str
    incentives: list[Incentive]


class Narrative(BaseModel):
    narrative_type: Optional[str] = None  # fear-driven, hype-driven, informational, opinionated, promotional, misleading, neutral
    narrative: Optional[str] = None  # Some models return 'narrative' instead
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
    incentives: list[Union[Incentive, IncentiveGroup]]
    narrative: Union[Narrative, dict]
    impact: Impact
    strategy: list[SuggestedAction]

    @model_validator(mode='before')
    @classmethod
    def transform_response(cls, data):
        """Transform LLM response to match schema."""
        if isinstance(data, dict):
            # Transform incentives if needed
            if 'incentives' in data and data['incentives']:
                transformed = []
                for inc in data['incentives']:
                    # If LLM returns grouped format, flatten it
                    if 'incentives' in inc and 'stakeholder_name' in inc:
                        for sub_inc in inc['incentives']:
                            transformed.append(Incentive(
                                stakeholder=inc['stakeholder_name'],
                                incentive_type=sub_inc.get('incentive_type', ''),
                                incentive_description=sub_inc.get('incentive_description', ''),
                                strength=sub_inc.get('strength', '')
                            ))
                    else:
                        transformed.append(inc)
                data['incentives'] = transformed

            # Transform narrative if needed
            if 'narrative' in data and isinstance(data['narrative'], dict):
                # Handle 'narrative' field vs 'narrative_type'
                if 'narrative' in data['narrative'] and 'narrative_type' not in data['narrative']:
                    data['narrative']['narrative_type'] = data['narrative'].get('narrative', 'neutral')

        return data


@router.post("/analyze", response_model=AnalyzeResponse)
async def analyze_content(
    request: AnalyzeRequest,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """
    Analyze content through the full multi-agent pipeline.
    Requires authentication. Free tier limited to 3 queries per month.
    """
    # Check rate limit and consume quota
    allowed, reset_date = await check_and_consume_quota(db, current_user)
    if not allowed:
        raise HTTPException(
            status_code=429,
            detail={
                "message": "Free quota exceeded. Upgrade to paid for unlimited queries.",
                "reset_date": reset_date.isoformat() if reset_date else None
            }
        )

    try:
        result = await run_analysis(
            content=request.content,
            content_type=request.content_type,
            persona=request.persona
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
