"""Run from the repository root with python3 -m scripts.eval_wk20_better_tools."""
import argparse
import json
import sqlite3
import time
from pathlib import Path

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--run-id", required=True)
    p.add_argument("--smoke", action="store_true", help="First question only; same ID resumes in full mode")
    p.add_argument("--db", default="results.db")
    args = p.parse_args()
    from src.agents.better_tools import build_w20_agent
    entries = [json.loads(s) for s in Path("data/brightpath_golden.jsonl").read_text().splitlines() if s.strip()]
    assert len(entries) == len({e["id"] for e in entries}) == 20
    tag = "better_tools_single_agent"
    with sqlite3.connect(args.db) as db:
        db.execute("""CREATE TABLE IF NOT EXISTS wk20_runs (
            run_id TEXT, path TEXT, question_id TEXT, question TEXT, reference_json TEXT,
            result_json TEXT, latency_ms REAL, PRIMARY KEY(run_id,path,question_id))""")
        for e in entries[:1] if args.smoke else entries:
            key = (args.run_id, tag, e["id"])
            if db.execute("SELECT 1 FROM wk20_runs WHERE run_id=? AND path=? AND question_id=?", key).fetchone():
                continue
            graph = build_w20_agent(memory_on=False)
            start = time.perf_counter()
            result = graph.run(e["question"])
            elapsed = (time.perf_counter()-start)*1000
            db.execute("INSERT INTO wk20_runs VALUES (?,?,?,?,?,?,?)",
                       (*key,e["question"],json.dumps(e),json.dumps(result.to_dict()),elapsed))
            db.commit()
            print(e["id"], result.stop_reason, [(s.tool,s.status) for s in result.steps], round(elapsed),"ms",flush=True)
            if args.smoke: print(result.answer)
        print("Saved:", db.execute("SELECT count(*) FROM wk20_runs WHERE run_id=? AND path=?", (args.run_id,tag)).fetchone()[0])
if __name__ == "__main__": main()
