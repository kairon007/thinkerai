"""
Strategy Generator Agent - generates persona-aware response strategies
"""
import json
from app.services.llm import call_llm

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

    try:
        data = json.loads(response)
        return data.get("suggested_actions", [])
    except json.JSONDecodeError:
        return []
