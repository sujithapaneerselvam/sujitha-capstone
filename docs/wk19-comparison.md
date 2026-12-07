# BrightPath: cost and complexity

Representative task: retrieve the leave rule and draft a cited email. Two logical steps; compare the two architectures using Notebook 1's Meter. Each counted decision has the same assumed unit price C. This is a design estimate, not an invoice or an end-to-end benchmark.

| Modelled calls per request | Supervisor + two workers | One agent |
|---|---:|---:|
| Supervisor planning | 1 | 0 |
| Worker planning | 2 | 0 |
| Work decisions | 2 | 2 |
| Worker returns | 2 | 0 |
| Final synthesis/answer | 1 | 1 |
| Total | 8 | 3 |
| Estimated cost per request (USD) | $0.00299376 | $0.00112266 |
| Multiplier | 2.67× | 1× |

Agents: 3 vs 1. Cross-agent message paths: 4 directed dispatch/return paths vs 0. The notebook latency proxy includes final synthesis and counts 5 vs 0; that is not elapsed time. The second worker depends on evidence from the first, so there is no independent work to overlap here. Multi-agent adds coordination errors, role drift and lost citations at hand-off. Single-agent still has retrieval errors and drafting errors.

The Week 18 usage log contained 20 priced chat calls, with a mean estimated cost of $0.00037422 per call, excluding embeddings. For the Week 19 lookup-and-draft task, the single-agent design uses 3 modelled calls ($0.00112266), while the supervisor-and-workers design uses 8 ($0.00299376), or 2.67× as much. These are projections based on Week 18 usage; no live Week 19 cost or quality comparison was performed.
Verdict: two additional agents and four message paths cost 2.67× as many modelled calls for the same bounded workflow. No quality improvement was measured.


