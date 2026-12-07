"""Price the W19 call-count model from an existing W18 log. No API calls."""
import json
import sys
from decimal import Decimal
from pathlib import Path

data = json.loads(Path(sys.argv[1]).read_text(), parse_float=Decimal)
rows = data if isinstance(data, list) else data.get("rows", data.get("results"))
if not isinstance(rows, list) or len(rows) != 10:
    raise SystemExit("Expected the full ten-request W18 run.")
prices = []
for row in rows:
    calls = row["usage_calls"]
    if not calls or row.get("issues"):
        raise SystemExit(f"Incomplete usage for {row['id']}; inspect the log.")
    for call in calls:
        stage = call.get("stage")
        if stage == "embedding":
            continue
        if stage not in ("router", "policy_answer") or call.get("estimated_usd") is None:
            raise SystemExit(f"Inspect usage schema for {row['id']}: keys={list(call)} stage={stage!r}")
        prices.append(Decimal(str(call["estimated_usd"])))
if not prices:
    raise SystemExit("No priced chat calls found.")
c = sum(prices) / len(prices)
print(f"Week 18 basis: {len(prices)} priced chat calls; mean estimated USD/call: ${c:.8f}.")
print(f"Week 19 model: single (3 calls) ${3*c:.8f}; multi (8 calls) ${8*c:.8f}; ratio 2.67×.")
