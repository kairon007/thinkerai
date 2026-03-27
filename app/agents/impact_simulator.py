"""
Impact Simulator Agent - projects possible outcomes
"""
import json
import logging
from app.services.llm import call_llm, _clean_json_response

logger = logging.getLogger(__name__)

SYSTEM_PROMPT = """You are an Impact Simulation Agent.

Based on claims, stakeholders, and incentives, simulate possible outcomes.

Output:
* short_term_effects (0–7 days)
* medium_term_effects (1–4 weeks)
* long_term_effects (1–6 months)

Each effect must include:
* description
* affected_stakeholders
* likelihood (low, medium, high)

Rules:
* Avoid deterministic claims
* Focus on plausible scenarios

Return ONLY valid JSON."""


async def simulate_impact(
    claims: list[dict],
    stakeholders: list[dict],
    incentives: list[dict]
) -> dict:
    """Simulate short, medium, and long-term impacts."""
    user_prompt = f"Claims: {json.dumps(claims)}\n\nStakeholders: {json.dumps(stakeholders)}\n\nIncentives: {json.dumps(incentives)}"

    response = await call_llm(SYSTEM_PROMPT, user_prompt)
    logger.info(f"Impact response: {response}")

    try:
        data = json.loads(_clean_json_response(response))
        # Handle case where LLM returns a dict with list values or direct lists
        if isinstance(data, list):
            # If it's a flat list, return empty structure
            return {
                "short_term_effects": [],
                "medium_term_effects": [],
                "long_term_effects": []
            }
        return {
            "short_term_effects": data.get("short_term_effects", []),
            "medium_term_effects": data.get("medium_term_effects", []),
            "long_term_effects": data.get("long_term_effects", [])
        }
    except json.JSONDecodeError:
        logger.error(f"Failed to parse impact response: {response}")
        return {
            "short_term_effects": [],
            "medium_term_effects": [],
            "long_term_effects": []
        }
