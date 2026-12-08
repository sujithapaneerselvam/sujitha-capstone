# W12 KPI Snapshot (M2)
**eval_mode:** `live`  
**kb_version:** `v2.w10`  
**golden_set:** 20 BrightPath entries (`data/brightpath_golden.jsonl`)


## 8-KPI dashboard snapshot

Live evaluation: 20 BrightPath questions, KB `v2.w10`.

| KPI ID | KPI | Value | Notes |
|---|---|---|---|
| KPI 1 | Task success rate | Not measured | Requires separate task-success scoring |
| KPI 2 | Grounded response rate | Answer-level rate not measured | Mean RAGAS faithfulness was 0.8720 across 20 questions. This is a grounding score, not the percentage of answers that passed review. |
| KPI 3 | Hallucination rate | Answer-level rate not measured | The complement of mean faithfulness was 0.1280. It does not tell us how many answers contained an unsupported claim. |
| KPI 4 | Retrieval hit rate | Not measured | Correct supporting chunk in top-k; distinct from context precision |
| KPI 5 | Tool success rate | N/A | Tools are outside this milestone |
| KPI 6 | Cost per query (USD) | Not measured | Usage cost was not verified |
| KPI 7 | End-to-end latency p50 / p95 (ms) | Unavailable from identified W12 evidence | The snapshot identifies the 20-question input set but does not link per-request timings for the live v2.w10 run. |
| KPI 8 | Escalation rate | N/A | Human escalation is outside this milestone |

Supporting live metrics: answer relevance **0.7108**, context precision
**0.7417**, and context recall **0.5625**. All four RAGAS metrics scored
all 20 questions. Faithfulness met its provisional threshold; the other
three fell below theirs. The relevance judge returned one generation
instead of the requested three.