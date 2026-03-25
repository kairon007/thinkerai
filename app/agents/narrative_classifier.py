"""
Narrative Classifier Agent - classifies narrative type and tone
"""
import json
import logging
from app.services.llm import call_llm

logger = logging.getLogger(__name__)

SYSTEM_PROMPT = """You are a Narrative Classification Agent.

Classify the dominant narrative in the content.

Possible categories:
* fear-driven
* hype-driven
* informational
* opinionated
* promotional
* misleading (if strong signals exist)
* neutral

Also extract:
* emotional_tone (positive, negative, neutral, mixed)
* persuasion_level (low, medium, high)

Return ONLY valid JSON."""


async def classify_narrative(parsed_content: dict, claims: list[dict]) -> dict:
    """Classify the narrative of the content."""
    user_prompt = f"Content: {json.dumps(parsed_content)}\n\nClaims: {json.dumps(claims)}"

    response = await call_llm(SYSTEM_PROMPT, user_prompt)
    logger.info(f"Narrative response: {response}")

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
            return {
                "narrative_type": "neutral",
                "emotional_tone": "neutral",
                "persuasion_level": "low"
            }
        return data
    except json.JSONDecodeError:
        logger.error(f"Failed to parse narrative response: {response}")
        return {
            "narrative_type": "neutral",
            "emotional_tone": "neutral",
            "persuasion_level": "low"
        }
