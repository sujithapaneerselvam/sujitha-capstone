# Week 22 — KPI Dashboard Snapshot

## Architecture under evaluation

BrightPath retains the single-agent LangGraph architecture
for the current policy Q&A workload. The supervisor-worker
architecture was evaluated as an alternative in Milestone 4.

## KPI comparison

| KPI | M3 — Week 18 | M4 — Single agent (selected) | M4 — Multi-agent |
|---|---:|---:|---:|
| Task Success Rate | 10/10 (100%) | 8/20 (40%) | 8/20 (40%) |
| Grounded Response Rate | 5/5 (100%) | 13/15 (86.7%) | 14/16 (87.5%) |
| Unsupported or misleading policy answers | 0/5 (0%) | 2/15 (13.3%) | 2/16 (12.5%) |
| Retrieval Hit Rate @3 | 5/5 (100%); separate retrieval run | 14/16 (87.5%) | 14/16 (87.5%) |
| Tool Success Rate | 5/5 (100%) | 34/34 (100%) | 35/35 (100%) |
| Mean estimated cost per query | $0.00074860 | $0.00041864 | $0.00045533 |
| Latency P50 | 7.325 s | 9.159 s | 8.840 s |
| Latency P95 | 66.894 s | 20.505 s | 14.634 s |
| Human escalation | No handoff observed in 10 saved traces | Not measured | Not measured |

## Weekly observations

- Both M4 architectures achieved the same task success rate
  of 40%. Delegation did not improve overall task completion.
- Grounding was slightly higher for the multi-agent variant,
  but the denominators differ because of the supported
  response on q17.
- Retrieval hit rate remained identical at 87.5%. Both
  architectures missed relevant evidence on q08 and q09.
- Tool execution success remained at 100%, although successful
  tool execution does not guarantee factual correctness.
- Multi-agent delegation increased estimated cost per query
  by approximately 8.8%.
- Multi-agent latency was lower in this experiment, particularly
  at P95, which improved by approximately 28.6%.
- Human escalation was not measured in the M4 evaluation.

## Trends and limitations

The M3 and M4 evaluations used different question sets,
sample sizes and evaluation conditions. Their results are
reported for historical tracking but should not be treated
as a controlled comparison or evidence of regression.

The M4 comparison is more directly comparable because both
architectures answered the same 20 golden questions under
matched evaluation conditions.

The latency results are based on only 20 requests per
architecture. Additional paired runs are needed before
treating the observed latency advantage as stable.

## Improvement recommendations

1. Improve retrieval for first-contact and onboarding
   questions, particularly q08 and q09.
2. Validate policy scope before generating advice, especially
   for international remote work and loss-reporting scenarios.
3. Improve response completeness against all material
   reference requirements.
4. Strengthen citation validation and abstention handling.
5. Repeat paired latency measurements with a larger sample.
6. Include human escalation measurements in future evaluations.

## Conclusion

Retain the single-agent architecture for the current
BrightPath workload. The multi-agent experiment did not
improve task completion or retrieval effectiveness and
introduced additional estimated cost.

The observed multi-agent latency advantage should be
re-evaluated with additional runs. Prioritize retrieval
quality, response completeness and policy grounding before
introducing further architectural complexity.

## Supporting evidence

- [M4 architecture comparison](../experiments/m4-multi-agent.md)
- [Per-answer evaluation scores](../experiments/m4-review-scored.csv)
- [ADR 0005 — Multi-agent decision](../adr/0005-multi-agent-decision.md)
