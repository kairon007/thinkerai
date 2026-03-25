"""
Strategy Generator Agent - generates persona-aware response strategies
"""
import json
import logging
from app.services.llm import call_llm

logger = logging.getLogger(__name__)

SYSTEM_PROMPT = """You are a Strategy Recommendation Agent.

Given all prior analysis and a user persona, generate safe, constructive actions.

Persona can be:
* creator
* founder
* general_user

Output:
* suggested_actions (max 5)

Each action:
* title
* description
* intent (inform, educate, critique, create)

Rules:
* NO financial advice
* NO manipulation tactics
* Focus on responsible and strategic responses

Return ONLY valid JSON."""


async def generate_strategy(
    parsed_content: dict,
    claims: list[dict],
    stakeholders: list[dict],
    incentives: list[dict],
    narrative: dict,
    impact: dict,
    persona: str
) -> list[dict]:
    """Generate strategy recommendations based on persona."""
    user_prompt = f"""Content: {json.dumps(parsed_content)}
Claims: {json.dumps(claims)}
Stakeholders: {json.dumps(stakeholders)}
Incentives: {json.dumps(incentives)}
Narrative: {json.dumps(narrative)}
Impact: {json.dumps(impact)}
Persona: {persona}"""

    response = await call_llm(SYSTEM_PROMPT, user_prompt)
    logger.info(f"Strategy response: {response}")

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
        # Handle case where LLM returns a list directly
        if isinstance(data, list):
            return data
        return data.get("suggested_actions", [])
    except json.JSONDecodeError:
        logger.error(f"Failed to parse strategy response: {response}")
        return []
