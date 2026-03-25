"""
Incentive Mapping Agent - infers stakeholder incentives
"""
import json
import logging
from app.services.llm import call_llm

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
        # Strip markdown code blocks if present
        clean_response = response.strip()
        if clean_response.startswith("```json"):
            clean_response = clean_response[7:]
        elif clean_response.startswith("```"):
            clean_response = clean_response[3:]
        if clean_response.endswith("```"):
            clean_response = clean_response[:-3]

        data = json.loads(clean_response)
        # Handle case where LLM returns a list directly instead of {"incentives": [...]}
        if isinstance(data, list):
            return data
        return data.get("incentives", [])
    except json.JSONDecodeError:
        logger.error(f"Failed to parse incentive response: {response}")
        return []
