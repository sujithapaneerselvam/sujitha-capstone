"""Week 18: estimate standard API cost from observed usage."""
import re

# USD per million tokens: uncached input, cached input, output.
CHAT_RATES = {
    "gpt-5-mini": (0.25, 0.025, 2.00),
    "gpt-4o-mini": (0.15, 0.075, 0.60),
}
EMBED_RATES = {"text-embedding-3-small": 0.02}


def estimate_usd(model, *, input_tokens, output_tokens=None, cached_tokens=None):
    """Return None for unknown models or incomplete usage."""
    name = re.sub(r"-\d{4}-\d{2}-\d{2}$", "", model or "")

    if type(input_tokens) is not int or input_tokens < 0:
        return None

    if name in EMBED_RATES:
        return input_tokens * EMBED_RATES[name] / 1_000_000

    if name not in CHAT_RATES:
        return None
    if type(output_tokens) is not int or output_tokens < 0:
        return None
    if type(cached_tokens) is not int or not 0 <= cached_tokens <= input_tokens:
        return None

    input_rate, cached_rate, output_rate = CHAT_RATES[name]
    return (
        (input_tokens - cached_tokens) * input_rate
        + cached_tokens * cached_rate
        + output_tokens * output_rate
    ) / 1_000_000