"""
Content Parser Agent - normalizes raw input to structured format
"""
import json
import logging
from typing import Optional
from app.services.llm import call_llm, _clean_json_response

logger = logging.getLogger(__name__)

SYSTEM_PROMPT = """You are a Content Normalization Agent.

Your job is to convert raw user input into a structured format.

Input may include:
* Plain text
* Tweet content
* URL (assume content is already fetched)
* Image caption/description

Extract:
* main_text
* language
* content_type (tweet, news, opinion, marketing, unknown)
* entities mentioned (people, companies, products)
* links (if any)

Rules:
* Do NOT infer beyond visible content
* Keep extraction literal
* If unsure, mark fields as null

Return ONLY valid JSON."""


async def parse_content(content: str, content_type: Optional[str] = None) -> dict:
    """Parse raw content into structured format."""
    user_prompt = f"Content: {content}"
    if content_type:
        user_prompt += f"\nContent type hint: {content_type}"

    response = await call_llm(SYSTEM_PROMPT, user_prompt)
    logger.info(f"Content parser response: {response}")

    try:
        return json.loads(_clean_json_response(response))
    except json.JSONDecodeError:
        logger.error(f"Failed to parse content response: {response}")
        # Fallback if LLM doesn't return valid JSON
        return {
            "main_text": content,
            "language": "en",
            "content_type": content_type or "unknown",
            "entities": [],
            "links": []
        }
