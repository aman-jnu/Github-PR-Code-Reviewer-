import httpx
import json
from app.core.config import get_settings

settings = get_settings()

async def get_code_review(diff: str) -> str:
    """
    Sends the git diff to the local Ollama LLM and returns a bug-focused code review.
    """
    prompt = f"""
    You are an expert senior software engineer and security researcher.
    Your task is to review the following git diff for a Pull Request.
    
    FOCUS:
    - Logic flaws and edge cases.
    - Security vulnerabilities (OWASP Top 10, etc.).
    - Potential runtime bugs and memory leaks.
    - Performance bottlenecks.

    IGNORE:
    - Stylistic nitpicks (indentation, trailing spaces).
    - Naming conventions (unless they cause confusion/bugs).
    - Missing documentation (unless critical).

    GIT DIFF:
    {diff}

    Provide your review in clear, actionable Markdown. If no major bugs are found, state "No critical bugs identified."
    """

    payload = {
        "model": settings.OLLAMA_MODEL,
        "prompt": prompt,
        "stream": False
    }

    async with httpx.AsyncClient(timeout=120.0) as client:
        try:
            response = await client.post(settings.OLLAMA_API_URL, json=payload)
            response.raise_for_status()
            result = response.json()
            return result.get("response", "Error: No response from LLM.")
        except Exception as e:
            return f"Error communicating with LLM: {str(e)}"
