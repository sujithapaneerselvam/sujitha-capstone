"""Optional usage log for a dedicated, sequential Week 18 evaluation."""
import os
import sqlite3
from contextlib import closing

from src.pipeline.wk18_cost import estimate_usd


def record_usage(stage, response, requested_model):
    path = os.getenv("WK18_USAGE_DB")
    if not path:
        return  # Normal application runs do not write evaluation records.

    model = getattr(response, "model", None) or requested_model
    usage = getattr(response, "usage", None)
    input_tokens = getattr(usage, "prompt_tokens", None)
    output_tokens = getattr(usage, "completion_tokens", None)
    details = getattr(usage, "prompt_tokens_details", None)
    cached_tokens = getattr(details, "cached_tokens", None)

    usd = estimate_usd(
        model,
        input_tokens=input_tokens,
        output_tokens=output_tokens,
        cached_tokens=cached_tokens,
    )

    with closing(sqlite3.connect(path, timeout=10)) as db, db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS usage_calls (
                id INTEGER PRIMARY KEY,
                stage TEXT NOT NULL,
                model TEXT NOT NULL,
                input_tokens INTEGER,
                cached_tokens INTEGER,
                output_tokens INTEGER,
                estimated_usd REAL
            )
        """)
        db.execute(
            """INSERT INTO usage_calls
               (stage, model, input_tokens, cached_tokens, output_tokens, estimated_usd)
               VALUES (?, ?, ?, ?, ?, ?)""",
            (stage, model, input_tokens, cached_tokens, output_tokens, usd),
        )