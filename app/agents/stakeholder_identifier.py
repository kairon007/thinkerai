"""
Stakeholder Identifier Agent - identifies stakeholders impacted by content
"""
import json
from app.services.llm import call_llm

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

    try:
        data = json.loads(response)
        return data.get("stakeholders", [])
    except json.JSONDecodeError:
        return []
