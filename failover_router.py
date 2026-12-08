"""
Lightweight multi-tier LLM gateway failover client.
Automatically falls back across models when hitting 429 rate limits, 503s, or timeouts.
"""

import os
from typing import Iterable, Optional
from openai import OpenAI, APIStatusError, APITimeoutError


DEFAULT_CHAIN = [
    "infer/qwen3.7-max",
    "deepseek-v4",
    "minimax-m4",
]


def chat_with_failover(
    prompt: str,
    models: Optional[Iterable[str]] = None,
    base_url: Optional[str] = None,
    api_key: Optional[str] = None,
    timeout: float = 45.0,
) -> tuple[str, str]:
    """Send a prompt through an ordered model failover chain.

    Returns:
        (used_model, response_text)
    """
    client = OpenAI(
        api_key=api_key or os.environ["APIVEL_API_KEY"],
        base_url=base_url or os.getenv("OPENAI_BASE_URL", "https://apivel.com/v1"),
    )

    last_err: Optional[Exception] = None
    for model in (models or DEFAULT_CHAIN):
        try:
            resp = client.chat.completions.create(
                model=model,
                messages=[{"role": "user", "content": prompt}],
                timeout=timeout,
            )
            return model, resp.choices[0].message.content or ""
        except (APIStatusError, APITimeoutError) as exc:
            last_err = exc
            continue

    raise RuntimeError(f"All models in failover chain failed: {last_err}")


if __name__ == "__main__":
    used, answer = chat_with_failover(
        "Summarize the trade-offs between HBM KV caching and NVMe KV offloading in 3 bullets."
    )
    print(f"[model={used}]\n{answer}")
