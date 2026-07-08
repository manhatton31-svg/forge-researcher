"""Optional LLM enhancement for research synthesis."""

import os
from typing import Optional

try:
    from openai import OpenAI
except ImportError:
    OpenAI = None  # type: ignore


def synthesize_with_llm(topic: str, findings: list[str]) -> Optional[str]:
    """Optionally enhance research synthesis via LLM."""
    if OpenAI is None:
        return None
    api_key = os.getenv("ASI_ONE_API_KEY") or os.getenv("OPENAI_API_KEY")
    if not api_key:
        return None
    try:
        client = OpenAI(
            base_url=os.getenv("LLM_BASE_URL", "https://api.asi1.ai/v1"),
            api_key=api_key,
        )
        response = client.chat.completions.create(
            model=os.getenv("LLM_MODEL", "asi1"),
            messages=[
                {
                    "role": "system",
                    "content": "Synthesize research findings into a concise executive summary. Cite uncertainty where data is limited.",
                },
                {
                    "role": "user",
                    "content": f"Topic: {topic}\nFindings:\n" + "\n".join(findings),
                },
            ],
            max_tokens=512,
            temperature=0.3,
        )
        return str(response.choices[0].message.content)
    except Exception:
        return None