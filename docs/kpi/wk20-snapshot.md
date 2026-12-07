# BrightPath — Week 20 KPI comparison

Run: `wk20-v2` · Path: `better_tools_single_agent` · Memory: off
Database: `results.db`, table `wk20_runs` · Questions: q01–q20

Week 20 used the 20-question BrightPath golden set. Week 18 used five
policy and five arithmetic questions. The two runs describe different
workloads, so their differences do not establish improvement or regression.

| KPI | M3 (Week 18) | Week 20 | Evidence and interpretation |
|---|---|---|---|
| 1. Task success | 10/10 | 8/20 (40%) | Under strict completeness scoring, q01–q07 and q16 passed. An expected abstention also required the recommended next step. |
| 2. Responses grounded against the corpus | 5/5 | 13/15 (86.7%) | Of 15 answers asserting a policy rule, 13 contained only supported material claims. Five abstentions or clarifications were excluded. An incomplete answer can still be grounded. |
| 3. Answers with unsupported or misleading policy claims | 0/5 | 2/15 (13.3%) | q11 gave misleading first-contact guidance; q18 asserted an unsupported ten-day international remote-work allowance. Same denominator as KPI 2. |
| 4. Retrieval hit @3 | 5/5 (100%) | 14/16 (87.5%) | Separate Week 20 retrieval-only rerun on q01–q16. A hit required at least one answer-supporting clause in the final three passages. q08 and q09 missed. Partial support counted; full answer correctness was scored separately. |
| 5. Tool execution success | 5/5 | 30/30 (100%) | `lookup_policy`: 19/19; `validate_citations`: 11/11. `prepare_email_draft` was not called. |
| 6. Estimated USD/query | $0.00074860 | Unmeasured for wk20-v2 | The saved Week 20 results contain no token usage, and no complete usage log attributable to this run has been identified. || 6. Estimated USD/query | $0.00074860 | Unmeasured for wk20-v2 | The saved Week 20 results contain no token usage, and no complete usage log attributable to this run has been identified. |
| 7. End-to-end latency, p50 / p95 | 7,325 / 66,894 ms | ≈13,202 / 47,367 ms | From the 20 printed request timings; p50 is the median and p95 uses nearest rank. |
| 8. Human escalation rate | See W18 snapshot | 0/20 observed in saved traces | No trace showed a transfer to a human. A clarification or offer to draft an email was not a handoff. Confirm coverage of any separate handoff channel before treating this as the system-wide rate. |

## What the new tools showed

The citation checker returned valid numbering on all 11 calls. On q11,
the markers were valid even though the first-contact guidance was misleading.
The checker tests marker numbering; factual support still requires policy
review. The email-draft tool was not exercised by this golden set.

Evidence: [Scored answer review](wk20-v2-answer-review-scored.md) ·
[Week 18 baseline](wk18-snapshot.md)
[Week 20 agent results: 20 questions](../../eval/logs/wk20-v2-agent-results.json)