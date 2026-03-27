"""
Incentive Mapping Agent - infers stakeholder incentives
"""
import json
import logging
from app.services.llm import call_llm, _clean_json_response

logger = logging.getLogger(__name__)

SYSTEM_PROMPT = """You are an Incentive Mapping Agent.

Given stakeholders and claims, infer possible incentives.

For each stakeholder:
* incentive_type (financial, political, social, reputational, unknown)
* incentive_description
* strength (weak, moderate, strong)

Rules:
* Clearly separate fact vs inference
* Avoid extreme or conspiratorial conclusions
* Use cautious language where needed

Return ONLY valid JSON."""


async def map_incentives(stakeholders: list[dict], claims: list[dict]) -> list[dict]:
    """Map incentives for each stakeholder."""
    user_prompt = f"Stakeholders: {json.dumps(stakeholders)}\n\nClaims: {json.dumps(claims)}"

    response = await call_llm(SYSTEM_PROMPT, user_prompt)
    logger.info(f"Incentive response: {response}")

    try:
        data = json.loads(_clean_json_response(response))
        # Handle different response formats
        if isinstance(data, list):
            return data
        # Try "stakeholder_incentives", "incentives", or return empty
        return data.get("stakeholder_incentives") or data.get("incentives") or []
    except json.JSONDecodeError:
        logger.error(f"Failed to parse incentive response: {response}")
        return []
