"""Run sequentially from the repository root. One JSON checkpoint per question/path."""
import json
import os
import sqlite3
import sys
import time
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
load_dotenv(ROOT / ".env", override=False)

from brightpath_crew import build_crew
from src.agents.better_tools import build_w20_agent
from src.agents.mock_llm import OpenAILLM

MODEL = "gpt-4o-mini"
LOGS = ROOT / "eval/logs/m4"
OUT = LOGS / "paired-v1"
TRACE = LOGS / "api-preflight-contexts.jsonl"
DB = Path(os.environ["WK18_USAGE_DB"])
OUT.mkdir(parents=True, exist_ok=True)

if not DB.is_file() or not TRACE.is_file():
    raise SystemExit("Missing usage database or retrieval trace; check API logging paths.")

entries = [
    json.loads(line)
    for line in (ROOT / "data/brightpath_golden.jsonl").read_text().splitlines()
    if line.strip()
]
assert len(entries) == len({e["id"] for e in entries}) == 20


def measure(entry, arch):
    if arch == "single":
        agent = build_w20_agent(llm=OpenAILLM(model=MODEL), memory_on=False)
        run = agent.run
    else:
        run = build_crew(MODEL)

    with sqlite3.connect(DB) as con:
        first_id = con.execute(
            "SELECT COALESCE(MAX(id), 0) FROM usage_calls"
        ).fetchone()[0]
    offset = TRACE.stat().st_size

    t0 = time.perf_counter()
    value = run(entry["question"])
    ms = round((time.perf_counter() - t0) * 1000)
    result = (value.to_dict() if arch == "single" else
              {k: value[k] for k in ("answer", "steps", "stop_reason", "turns")})

    with TRACE.open("rb") as f:
        f.seek(offset)
        retrievals = [json.loads(line) for line in f if line.strip()]
    with sqlite3.connect(DB) as con:
        con.row_factory = sqlite3.Row
        usage = [dict(r) for r in con.execute(
            "SELECT * FROM usage_calls WHERE id > ? ORDER BY id", (first_id,)
        )]

    steps = result["steps"]
    lookups = [s for s in steps if s["tool"] == "lookup_policy"]
    successful = sum(s["status"] == "ok" for s in lookups)
    stages = [r["stage"] for r in usage]
    issues = []

    if len(retrievals) != successful:
        issues.append("Successful lookup count differs from retrieval trace count")
    if any(r.get("cache_hit") is not False or
           r.get("chunks_used") != len(r.get("contexts", [])) or
           len(r.get("contexts", [])) != len(r.get("citations", []))
           for r in retrievals):
        issues.append("Incomplete passage evidence or unexpected cache hit")

    # A legitimate no-lookup answer can have router-only cost.
    priced = (
        "router" in stages
        and stages.count("embedding") >= successful
        and stages.count("policy_answer") >= successful
        and all(r["estimated_usd"] is not None for r in usage)
        and all(s["status"] == "ok" for s in lookups)
    )
    if not priced:
        issues.append("Full request cost not verified")
    if any(s["status"] != "ok" for s in steps):
        issues.append("Non-ok tool execution; inspect the observation")
    if result["stop_reason"] != "final":
        issues.append(f"Stop reason: {result['stop_reason']}")

    return {
        "id": entry["id"], "architecture": arch, "question": entry["question"],
        "requested_router_model": MODEL, "memory_on": False,
        "reference": entry, "result": result, "retrievals": retrievals,
        "usage": usage, "latency_ms": ms,
        "estimated_usd": sum(r["estimated_usd"] for r in usage) if priced else None,
        "issues": issues,
    }


for i, entry in enumerate(entries):
    order = ("single", "multi") if i % 2 == 0 else ("multi", "single")
    for arch in order:
        path = OUT / f"{entry['id']}-{arch}.json"
        if path.exists():
            continue
        print("Running:", entry["id"], arch, flush=True)
        row = measure(entry, arch)
        tmp = path.with_suffix(".tmp")
        tmp.write_text(json.dumps(row, indent=2, ensure_ascii=False) + "\n")
        tmp.replace(path)
        print("Saved:", path.name, "|", row["latency_ms"], "ms |",
              row["estimated_usd"], "| issues:", row["issues"], flush=True)
        if row["issues"]:
            raise SystemExit("Checkpoint retained. Review this row before resuming.")

print("Saved question/path records:", len(list(OUT.glob("*.json"))), "/ 40")