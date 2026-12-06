
import json
import os
import sqlite3
import time
from datetime import datetime, timezone
from pathlib import Path

from src.agents.brightpath_agent import build_brightpath_agent
from src.agents.graph import GraphAgent
from src.agents.mock_llm import OpenAILLM

db_path = Path(os.environ["WK18_USAGE_DB"])
stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
report = db_path.parent / f"wk18-live-usage-full-{stamp}.json"

def usage_since(last_id):
    if not db_path.exists():
        return []
    with sqlite3.connect(db_path) as db:
        db.row_factory = sqlite3.Row
        if not db.execute(
            "SELECT 1 FROM sqlite_master WHERE type='table' AND name='usage_calls'"
        ).fetchone():
            return []
        return [dict(row) for row in db.execute(
            "SELECT * FROM usage_calls WHERE id > ? ORDER BY id", (last_id,)
        )]

cases = [
    ("P1", "policy", "How many days of paid annual leave does an eligible employee receive for a complete calendar year?"),
    ("M1", "math", "What is (320 + 480) * 2?"),
    ("P2", "policy", "Under BrightPath policy, how far in advance should I request three consecutive days of annual leave?"),
    ("M2", "math", "What is 15% of 240?"),
    ("P3", "policy", "What are BrightPath's standard collaboration hours for remote employees?"),
    ("M3", "math", "Convert 90 minutes to hours."),
    ("P4", "policy", "Which family members can a BrightPath employee register as medical-plan dependants?"),
    ("M4", "math", "If 12 boxes each hold 8 items, how many items are there?"),
    ("P5", "policy", "Under BrightPath's travel policy, which flight class should I book for a four-hour business flight?"),
    ("M5", "math", "What is the average of 18, 24, and 30?"),
]

results = []
for question_id, label, question in cases:
    prior = usage_since(0)
    last_id = prior[-1]["id"] if prior else 0
    agent = GraphAgent(build_brightpath_agent(OpenAILLM(), memory_on=False))

    start = time.perf_counter()
    result = agent.run(question)
    elapsed_ms = round((time.perf_counter() - start) * 1000)

    calls = usage_since(last_id)
    stages = [c["stage"] for c in calls]
    steps = [(s.tool, s.status) for s in result.steps]
    policy_called = any(name == "lookup_policy" for name, _ in steps)
    issues = []

    if "router" not in stages:
        issues.append("No router usage captured")
    if any(c["estimated_usd"] is None for c in calls):
        issues.append("At least one recorded call is unpriced")
    if any(status != "ok" for _, status in steps):
        issues.append("A tool did not complete successfully")
    if result.stop_reason != "final":
        issues.append(f"Unexpected stop reason: {result.stop_reason}")
    if label == "math" and policy_called:
        issues.append("Math unexpectedly used policy retrieval")
    if label == "policy":
        if not policy_called:
            issues.append("Policy tool was not called")
        if not {"embedding", "policy_answer"}.issubset(stages):
            issues.append("Full policy path not observed; check cache or server logging")

    estimate = None if issues else sum(c["estimated_usd"] for c in calls)
    row = dict(id=question_id,case=label, question=question, answer=result.answer,
               latency_ms=elapsed_ms, tool_steps=steps, usage_calls=calls,
               estimated_usd=estimate, issues=issues)
    results.append(row)
    report.write_text(json.dumps(results, indent=2), encoding="utf-8")
    print(label, "| stages:", stages, "| latency_ms:", elapsed_ms,
          "| estimated_usd:", estimate, "| issues:", issues, flush=True)

print("Saved:", report)


from math import ceil
from statistics import mean, median

assert len(results) == 10 and len({r["id"] for r in results}) == 10
times = sorted(r["latency_ms"] for r in results)

print(f"KPI 7 — latency p50 (median): {median(times):,.1f} ms")
print(f"KPI 7 — latency p95 (nearest rank): {times[ceil(0.95 * len(times)) - 1]:,} ms")

incomplete = [r["id"] for r in results if r["estimated_usd"] is None]
if incomplete:
    print("KPI 6 — incomplete; review usage for:", ", ".join(incomplete))
else:
    print(f"KPI 6 — estimated cost/query: "
          f"${mean(r['estimated_usd'] for r in results):.8f}")