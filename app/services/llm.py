"""
LLM Service - handles calls to Z.AI using OpenAI SDK
"""
import os
import json
from dotenv import load_dotenv
from openai import AsyncOpenAI

load_dotenv()

client = AsyncOpenAI(
    api_key=os.getenv("ZAI_API_KEY"),
    base_url="https://api.z.ai/api/paas/v4/"
)

# glm-5 is the default model
DEFAULT_MODEL = "glm-5"


async def call_llm(
    system_prompt: str,
    user_prompt: str,
    model: str = DEFAULT_MODEL,
    max_tokens: int = 1024
) -> str:
    """
    Call Z.AI LLM and return the response text.
    """
    response = await client.chat.completions.create(
        model=model,
        max_tokens=max_tokens,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ]
    )

    return response.choices[0].message.content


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
