# M4 — BrightPath architecture comparison

Both architectures answered the same 20 golden questions with memory off, gpt-4o-mini routing and uncached policy lookup. Execution order alternated by question. Smoke tests are excluded. The supervisor delegates lookup and citation checking to separate workers.

| KPI | Single agent | Supervisor + workers |
|---|---:|---:|
| Task success | 8/20 (40%) | 8/20 (40%) |
| Grounded policy answers | 13/15 (86.7%) | 14/16 (87.5%) |
| Retrieval hit @3 | 14/16 (87.5%) | 14/16 (87.5%) |
| Tool execution success | 34/34 (100%) | 35/35 (100%) |
| Mean estimated USD/query | $0.00041864 | $0.00045533 |
| End-to-end latency p50 | 9.159 s | 8.840 s |
| End-to-end latency p95 | 20.505 s | 14.634 s |

## Review method

Task success requires all material reference elements, including follow-up guidance on unanswerable questions. Grounding considers substantive policy claims against captured passages and excludes pure abstentions. On q17 the supervisor's receipts/city-limit statement is supported; the single agent only abstained. That accounts for the different grounding denominators. Hit @3 requires at least one supporting clause in the first lookup for q01–q16; partial support counts. Successful tool execution does not establish factual accuracy.

## Decision evidence

Both paths passed q01–q07 and q16. Both missed retrieval on q08 and q09, gave misleading loss-reporting advice on q11, and generalized a domestic remote-work example to international work on q18. On q15 the single agent covered access removal but omitted equipment safeguards, whereas the supervisor covered equipment but could not resolve access removal.

Retain the single agent for this workload: delegation did not improve task completion or retrieval hits and cost about 8.8% more per query. The supervisor had lower measured latency in this run; repeat the paired timing before treating that advantage as stable. P95 is the second-slowest request of 20 per architecture. Prioritize better retrieval for first-contact and onboarding questions and verify policy scope before drafting advice.

[Per-answer review](m4-review-scored.csv)
