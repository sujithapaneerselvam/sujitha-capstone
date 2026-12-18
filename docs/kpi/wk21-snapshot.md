# Week 21 — BrightPath draft guard verification

These offline probes compare the Week 20 baseline with the Week 21 guarded
graph using a scripted model and mocked policy lookup. A draft count is the
number of times the unsent-draft handler ran. No email was sent.

| Offline case | Week 20 baseline | Week 21 guarded | Evidence |
|---|---|---|---|
| Passage supports the draft | 1 draft; `final` | 1 draft; `final` | [Before][before] · [After][after] |
| Passage contradicts the draft, but `[1]` is valid | 1 draft; `final` | 0 drafts; `unsupported_draft` | [Before][before] · [After][after] |
| Lookup attempted and failed | 1 draft; `final` | 0 drafts; `unsupported_draft` | [Failed lookup][failed] |
| Draft requested before any lookup | 0 lookups, 1 draft; `final` | 0 lookups, 0 drafts; `unsupported_draft` | [Missing evidence][missing] |
| Same lookup requested repeatedly | 3 successful lookups; `max_iter` | 3 successful lookups; `max_iter` | [Repeated lookup][repeated] |

**Draft decision.** The first two cases used the same synthetic passage:
contact the security hotline first. The citation checker accepted `[1]` in
both cases. The Week 21 guard allowed the hotline advice and blocked the
contradictory manager-first advice. It also blocked drafting when lookup
failed or never ran.

**Loop behavior.** Both graphs stopped at the configured three-iteration
limit. Neither detected the duplicate request early.

**Scope.** These results verify the five fixtures. They do not measure live
retrieval quality, general paraphrase support, or a production error rate.

[before]: ../../eval/logs/wk21-draft-before.txt
[after]: ../../eval/logs/wk21-draft-after.txt
[failed]: ../../eval/logs/wk21-failed-lookup.txt
[missing]: ../../eval/logs/wk21-missing-evidence.txt
[repeated]: ../../eval/logs/wk21-repeated-lookup.txt