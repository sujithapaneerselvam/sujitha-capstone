# ADR 0005 — Retain one agent for BrightPath policy Q&A

**Status:** Accepted for Milestone 4  
**Decider:** Sujitha Panneerselvam

## Context and decision

BrightPath answers employee questions from one policy corpus. Checking a citation depends on first retrieving the policy; adding a worker does not make those steps independent. Keep the single LangGraph agent with scoped tools. Preserve the supervisor/worker implementation as an experiment.

## Alternatives and measured results

The alternative used a LangGraph supervisor to delegate policy lookup to a retrieval worker and citation validation to a tool worker. Both configurations answered the same 20 questions with memory off, uncached policy lookups and the same requested router model. Execution order alternated. The 40 scored requests exclude preflight calls.

| Measure | Single agent | Supervisor/workers |
|---|---:|---:|
| Task success | 8/20 | 8/20 |
| Grounded policy answers | 13/15 | 14/16 |
| First lookup with supporting evidence in top three | 14/16 | 14/16 |
| Successful tool executions | 34/34 | 35/35 |
| Mean estimated USD/query | $0.00041864 | $0.00045533 |
| Latency p50 / p95 | 9.159 / 20.505 s | 8.840 / 14.634 s |

## Rationale and trade-offs

Delegation cost about 8.8% more without improving task completion or retrieval hits. Each path made two unsupported or misleading policy claims under the answer-level scoring rule; the grounding denominators differ because the supervisor asserted a supported meal-reimbursement rule on q17 while the single agent abstained. Both paths missed the security-hotline clause on q08. Improving retrieval for that question is a more direct next investment than introducing another handoff.

The strongest argument for delegation was latency: its p95 was 5.871 seconds lower. With only 20 requests per configuration, p95 is the second-slowest result. Retaining one agent accepts that observed disadvantage and leaves routing dependent on one decision-maker. Keep bounded iterations and verify policy support before drafting; successful tool execution alone cannot establish correct advice.

## When to revisit

Repeat the paired evaluation if BrightPath adds a second corpus requiring distinct expertise, gains independent tasks that workers can perform concurrently, or adopts a latency target the single agent misses. Reconsider delegation if repeated runs show a material quality or latency benefit that justifies its additional cost.

[Paired comparison](../experiments/m4-multi-agent.md) · [Per-answer scores](../experiments/m4-review-scored.csv) · [Week 22 KPI snapshot](../kpi/wk22-snapshot.md)
