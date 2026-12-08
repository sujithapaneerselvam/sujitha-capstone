# Week 7 — BrightPath embedding comparison

Both models were evaluated on the same 20 questions at top-k 10.

| Metric | text-embedding-3-small | text-embedding-3-large |
|---|---:|---:|
| Run ID | 1788355592 | 1788355888 |
| Expected-source hits @10, answerable questions | 16/16 | 16/16 |
| Document hits across the full set | 16/20 | 16/20 |
| Mean latency | 2,733.80 ms | 2,487.78 ms |
| p50 latency | 2,323.63 ms | 2,239.18 ms |
| p95 latency | Not reported | Not reported |
| Recorded pipeline cost/query | $0.000167 | $0.000165 |

The large model retrieved the expected source no more often than the
small model. It had lower mean latency in this comparison, but one run
per model does not establish a repeatable speed advantage.

The four questions without expected sources require separate abstention
review. Task success, grounded response rate, and hallucination rate were
not established by this experiment. Embedding charges were not separately
verified. Agent tool success and human escalation: N/A at M2.

Evidence: [Week 7 embedding experiment](../runs/week7-embedding.md).