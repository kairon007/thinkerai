"""
LLM Service - handles calls to Z.AI using OpenAI SDK
"""
import os
import json
import logging
from dotenv import load_dotenv
from openai import AsyncOpenAI

logger = logging.getLogger(__name__)

load_dotenv()

client = AsyncOpenAI(
    api_key=os.getenv("ZAI_API_KEY"),
    base_url="https://api.z.ai/api/paas/v4/"
)

# glm-5 is the default model
DEFAULT_MODEL = "glm-5"

# Langfuse client for observability
_langfuse = None


def get_langfuse():
    """Get or create Langfuse client (lazy init).
    Uses environment variables: LANGFUSE_PUBLIC_KEY, LANGFUSE_SECRET_KEY, LANGFUSE_HOST
    """
    global _langfuse
    if _langfuse is None and os.getenv("LANGFUSE_PUBLIC_KEY"):
        from langfuse import get_client
        # Set env vars if provided (Langfuse SDK reads them automatically)
        os.environ.setdefault("LANGFUSE_SECRET_KEY", os.getenv("LANGFUSE_SECRET_KEY", ""))
        os.environ.setdefault("LANGFUSE_HOST", os.getenv("LANGFUSE_HOST", "https://cloud.langfuse.com"))
        _langfuse = get_client()
        _langfuse.flush()
    return _langfuse


def _clean_json_response(response: str) -> str:
    """Clean markdown code blocks from LLM response."""
    clean = response.strip()
    if clean.startswith("```json"):
        clean = clean[7:]
    elif clean.startswith("```"):
        clean = clean[3:]
    if clean.endswith("```"):
        clean = clean[:-3]
    return clean.strip()


async def call_llm(
    system_prompt: str,
    user_prompt: str,
    model: str = DEFAULT_MODEL,
    max_tokens: int = 4096
) -> str:
    """
    Call Z.AI LLM and return the response text.
    """
    import time
    start_time = time.perf_counter()
    langfuse = get_langfuse()

    logger.info(f"LLM call - prompt length: {len(user_prompt)}")
    response = await client.chat.completions.create(
        model=model,
        max_tokens=max_tokens,
        temperature=0.7,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ]
    )

    latency_ms = (time.perf_counter() - start_time) * 1000

    content = response.choices[0].message.content
    if content is None or content.strip() == "":
        logger.warning("LLM returned empty content")
        content = "{}"

    # Track with Langfuse if available
    if langfuse:
        try:
            with langfuse.start_as_current_observation(
                as_type="generation",
                name=f"call_llm:{model}",
                model=model,
                input=user_prompt,
                model_parameters={"temperature": 0.7, "max_tokens": max_tokens}
            ) as generation:
                generation.update(
                    output=content,
                    usage={
                        "prompt_tokens": response.usage.prompt_tokens if response.usage else None,
                        "completion_tokens": response.usage.completion_tokens if response.usage else None,
                        "total_tokens": response.usage.total_tokens if response.usage else None
                    },
                    metadata={"latency_ms": latency_ms}
                )
        except Exception as e:
            logger.warning(f"Failed to track with Langfuse: {e}")

    logger.info(f"LLM response length: {len(content)}")
    return content


async def call_llm_json(
    system_prompt: str,
    user_prompt: str,
    model: str = DEFAULT_MODEL,
    max_tokens: int = 1024
) -> dict:
    """
    Call Z.AI LLM and parse JSON response.
    Includes retry logic for invalid JSON.
    """
    for attempt in range(3):
        response = await call_llm(system_prompt, user_prompt, model, max_tokens)
        try:
            return json.loads(response)
        except json.JSONDecodeError:
            if attempt == 2:
                return {"error": "Failed to parse JSON", "raw": response}
            user_prompt += "\n\nIMPORTANT: Return ONLY valid JSON. No markdown formatting."
