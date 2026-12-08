"""Compare cold and warm semantic-cache passes on the same golden set."""

import argparse
import json
import math
from pathlib import Path
from statistics import median
from tempfile import TemporaryDirectory
from time import perf_counter

from src.rag.cache import SemanticCache
from src.rag.qdrant_rag import ask_rag

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_GOLDEN = ROOT / "data" / "golden_set.jsonl"


def run_pass(label, questions, cache, kb_version):
    latencies = []
    hits = 0

    for question in questions:
        started = perf_counter()
        result = ask_rag(
            question,
            use_cache=True,
            semantic_cache=cache,
            kb_version=kb_version,
        )
        latencies.append((perf_counter() - started) * 1000)
        hits += int(result["cache_hit"])

    ordered = sorted(latencies)
    return {
        "pass": label,
        "questions": len(ordered),
        "hits": hits,
        "misses": len(ordered) - hits,
        "p50_ms": round(median(ordered), 2),
        "p95_ms": round(ordered[math.ceil(0.95 * len(ordered)) - 1], 2),
        "cost_usd": None,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--kb-version", required=True,
                        help="Version of the KB actually being evaluated")
    parser.add_argument("--golden", type=Path, default=DEFAULT_GOLDEN)
    args = parser.parse_args()

    questions = [
        json.loads(line)["question"]
        for line in args.golden.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    if not questions:
        raise SystemExit(f"No questions found in {args.golden}")

    # Start empty, then reuse the SAME cache for the warm pass.
    with TemporaryDirectory() as directory:
        cache = SemanticCache(Path(directory) / "measurement.db")
        results = [
            run_pass(label, questions, cache, args.kb_version)
            for label in ("cold", "warm")
        ]

    print(json.dumps({
        "kb_version": args.kb_version,
        "golden_set": str(args.golden),
        "results": results,
        "cost_note": "Unmeasured: complete embedding token usage was not recorded.",
    }, indent=2))


if __name__ == "__main__":
    main()