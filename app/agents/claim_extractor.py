"""
Claim Extractor Agent - extracts explicit and implicit claims
"""
import json
import logging
from app.services.llm import call_llm, _clean_json_response

logger = logging.getLogger(__name__)

SYSTEM_PROMPT = """You are a Claim Extraction Agent.

Given structured content, extract explicit and implicit claims.

A claim is:
* A statement that can be true/false
* A prediction
* A causal assertion

Output:
* claims (array)

Each claim must include:
* claim_text
* claim_type (fact, opinion, prediction, causal)
* confidence (low, medium, high)

Rules:
* Do NOT hallucinate claims
* Keep claims concise
* Max 5 claims

Return ONLY valid JSON."""


async def extract_claims(parsed_content: dict) -> list[dict]:
    """Extract claims from parsed content."""
    user_prompt = f"Parsed content: {json.dumps(parsed_content)}"

    response = await call_llm(SYSTEM_PROMPT, user_prompt)
    logger.info(f"Claims response: {response}")

    try:
        data = json.loads(_clean_json_response(response))
        # Handle case where LLM returns a list directly instead of {"claims": [...]}
        if isinstance(data, list):
            return data
        return data.get("claims", [])
    except json.JSONDecodeError:
        logger.error(f"Failed to parse claims response: {response}")
        return []
