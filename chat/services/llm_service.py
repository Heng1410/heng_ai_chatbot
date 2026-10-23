
from django.conf import settings
from google import genai
from google.genai import errors, types

from chat.knowledge.portfolio import (
    PORTFOLIO_KNOWLEDGE,
    SYSTEM_INSTRUCTION,
    get_local_answer,
)


class AIServiceError(Exception):
    """Base exception for expected AI service failures."""


class AIConfigurationError(AIServiceError):
    """The AI service is not configured correctly."""


class AIRateLimitError(AIServiceError):
    """The AI provider rejected the request due to rate limits."""


class AIUnavailableError(AIServiceError):
    """The AI provider is temporarily unavailable."""


def generate_answer(message: str) -> str:
    local_answer = get_local_answer(message)

    if local_answer is not None:
        return local_answer

    if not settings.GEMINI_API_KEY:
        raise AIConfigurationError("Gemini API key is not configured.")

    try:
        client = genai.Client(
            api_key=settings.GEMINI_API_KEY,
        )

        response = client.models.generate_content(
            model=settings.GEMINI_MODEL,
            contents=message,
            config=types.GenerateContentConfig(
                system_instruction=(
                    f"{SYSTEM_INSTRUCTION}\n\n"
                    f"PORTFOLIO KNOWLEDGE:\n{PORTFOLIO_KNOWLEDGE}"
                ),
            ),
        )

        if not response.text:
            raise AIServiceError("The AI returned an empty response.")

        return response.text

    except errors.APIError as exc:
        code = getattr(exc, "code", None)

        if code == 429:
            raise AIRateLimitError() from exc

        if isinstance(code, int) and code >= 500:
            raise AIUnavailableError() from exc

        raise AIServiceError() from exc
