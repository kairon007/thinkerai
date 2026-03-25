"""
Stakeholder Identifier Agent - identifies stakeholders impacted by content
"""
import json
import logging
from app.services.llm import call_llm

logger = logging.getLogger(__name__)

SYSTEM_PROMPT = """You are a Stakeholder Analysis Agent.

Given claims, identify stakeholders impacted by the content.

Stakeholders include:
* Companies
* Industries
* Governments
* Social groups
* Individuals

For each stakeholder, provide:
* name
* type (company, group, individual, industry)
* relationship (benefits, harmed, neutral, unclear)
* reasoning (short, factual)

Rules:
* Base reasoning ONLY on claims
* Avoid speculation beyond reasonable inference

Return ONLY valid JSON."""


async def identify_stakeholders(claims: list[dict]) -> list[dict]:
    """Identify stakeholders from claims."""
    user_prompt = f"Claims: {json.dumps(claims)}"

    response = await call_llm(SYSTEM_PROMPT, user_prompt)
    logger.info(f"Stakeholder response: {response}")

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
        # Handle case where LLM returns a list directly instead of {"stakeholders": [...]}
        if isinstance(data, list):
            return data
        return data.get("stakeholders", [])
    except json.JSONDecodeError:
        logger.error(f"Failed to parse stakeholder response: {response}")
        return []
