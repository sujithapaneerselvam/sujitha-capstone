# Week 18 — BrightPath KPI Snapshot (M3)

## Evaluation scope

The live routing check used 10 questions: five BrightPath policy questions
and five arithmetic questions. All five policy questions called
lookup_policy once with status ok. All five arithmetic questions skipped
retrieval. Routing accuracy was 10/10. Routing accuracy is reported
separately from factual correctness and retrieval hit rate.

| # | KPI | Week 18 result | Evidence or remaining work |
|---|---|---|---|
| 1 | Task success rate | 10/10 (100%) | Reviewed final answers against the expected policy facts (5/5) and arithmetic results (5/5). [Per-question review](../wk18-routing-check.md). |
| 2 | Grounded response rate | 5/5 (100%) | All material policy claims in the five original policy answers were supported by their cited corpus text. Arithmetic questions excluded. |
| 3 | Hallucination rate | 0/5 (0%) | No reviewed policy answer contained an unsupported or contradicted material claim. Same five-answer denominator as KPI 2. |
| 4 | Retrieval hit rate @3 | 5/5 (100%) | Week 18 retrieval-only rerun on P1–P5. The first supporting passage was at rank 1 for P1, P2, P3, and P5, and at rank 2 for P4. Arithmetic questions excluded. |
| 5 | Tool success rate | 5/5 (100%) | Five successful lookup_policy calls out of five attempts in the routing run. |
| 6 | Estimated API cost per query (USD) | $0.00074860 | Mean across 10 live requests, calculated from recorded token usage and model rates. This is an estimate, not a billed Vocareum charge. |
| 7 | End-to-end latency p50 / p95 | 7,325 ms / 66,894 ms | Timed around GraphAgent.run(). p50 is the median; p95 uses nearest rank and equals the slowest request for n=10. |
| 8 | Human escalation rate | 0/10 (0%) | No request was handed to a human for resolution in the ten-question routing check (five policy, five arithmetic). [Routing evidence](../wk18-routing-check.md). |

Evidence: [Week 18 routing check](../wk18-routing-check.md)
[KPI 6–7 evidence: 10-question live measurement](../../eval/logs/wk18-live-usage-full-20261204T125037635725Z.json)

KPI 4 = number of questions with a supporting passage in the top 3 ÷ 5. Label it as the Week 18 retrieval-only rerun