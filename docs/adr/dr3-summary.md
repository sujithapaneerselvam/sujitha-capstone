| KPI | M2 — Week 12 | M3 — Week 18 |
|---|---|---|
| 1. Task success | Not measured | 10/10 correct: five policy and five arithmetic |
| 2. Grounded response | 0.8720 RAGAS faithfulness | 5/5 policy answers fully supported in manual review |
| 3. Hallucination | 0.1280 unsupported-claim proxy | 0/5 policy answers contained an unsupported material claim |
| 4. Retrieval hit rate | Not measured | 5/5 in the separate top-3 retrieval rerun |
| 5. Tool success | Outside M2 scope | 5/5 attempted policy calls succeeded |
| 6. Estimated API cost/query | Not measured | $0.00074860 across ten instrumented requests |
| 7. End-to-end latency, p50 / p95 | Not reported in the M2 draft | 7,325 ms / 66,894 ms |
| 8. Human escalation | Outside M2 scope | 0/10 observed in the routing traces, once verified as above |

M2 evaluated 20 policy questions; M3 used five policy and five arithmetic questions. M2 faithfulness and its hallucination proxy are claim-level scores, while M3 used manual answer-level verdicts. These figures do not establish a percentage improvement between milestones. The M3 decision is to retain selective retrieval and keep external writes gated.