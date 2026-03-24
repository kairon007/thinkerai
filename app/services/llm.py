"""
LLM Service - handles calls to Anthropic Claude
"""
import os
import json
from typing import Optional
import anthropic

client = anthropic.Anthropic(
    api_key=os.getenv("ANTHROPIC_API_KEY")
)

DEFAULT_MODEL = "claude-3-5-sonnet-20241022"


async def call_llm(
    system_prompt: str,
    user_prompt: str,
    model: str = DEFAULT_MODEL,
    max_tokens: int = 4096
) -> str:
    """
    Call Claude LLM and return the response text.
    """
    message = client.messages.create(
        model=model,
        max_tokens=max_tokens,
        system=system_prompt,
        messages=[
            {"role": "user", "content": user_prompt}
        ]
    )

    return message.content[0].text


async def call_llm_json(
    system_prompt: str,
    user_prompt: str,
    model: str = DEFAULT_MODEL,
    max_tokens: int = 4096
) -> dict:
    """
    Call Claude LLM and parse JSON response.
    Includes retry logic for invalid JSON.
    """
    for attempt in range(3):
        response = await call_llm(system_prompt, user_prompt, model, max_tokens)
        try:
            return json.loads(response)
        except json.JSONDecodeError:
            if attempt == 2:
                # Last attempt failed, return error structure
                return {"error": "Failed to parse JSON", "raw": response}
            # Retry with stricter prompt
            user_prompt += "\n\nIMPORTANT: Return ONLY valid JSON. No markdown formatting."
