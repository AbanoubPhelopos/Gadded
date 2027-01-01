"""Shared Gemini call primitives used by the regulatory and vendor modules.

Both helpers return `None` (never raise) on any failure, so an LLM outage in one stage
never invalidates the deterministic results computed elsewhere.

`gemini-flash-latest` always has thinking enabled on this account tier. Hidden reasoning
tokens count against `max_output_tokens`, so every call budgets generously or the visible
output comes back truncated.
"""

from __future__ import annotations

import json

from google.genai import types

DEFAULT_MODEL = "gemini-flash-latest"


def gemini_json_call(
    client, model: str, system_instruction: str, user_content: str, max_output_tokens: int = 4000
) -> dict | None:
    """One JSON-mode call. Returns the parsed dict, or None on any failure."""
    try:
        resp = client.models.generate_content(
            model=model,
            contents=user_content,
            config=types.GenerateContentConfig(
                system_instruction=system_instruction,
                response_mime_type="application/json",
                max_output_tokens=max_output_tokens,
            ),
        )
        return json.loads(resp.text)
    except Exception:
        return None


def gemini_text_call(
    client, model: str, system_instruction: str, user_content: str, max_output_tokens: int = 1500
) -> str | None:
    """One plain-text call. Returns the response text, or None on any failure."""
    try:
        resp = client.models.generate_content(
            model=model,
            contents=user_content,
            config=types.GenerateContentConfig(
                system_instruction=system_instruction,
                max_output_tokens=max_output_tokens,
            ),
        )
        return resp.text
    except Exception:
        return None
