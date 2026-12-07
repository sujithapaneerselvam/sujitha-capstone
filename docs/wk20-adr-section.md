## Week 20 — One agent with scoped tools

**Decision:** Keep one BrightPath graph agent. `lookup_policy` remains
responsible for retrieval. Keep `validate_citations` as a check on numbered
references, and retain `prepare_email_draft` for explicit drafting requests.
The draft tool produces an unsent draft; delivery requires separate approval.

In `wk20-v2`, all 30 attempted tool calls succeeded: 19 policy lookups and
11 citation checks. Only 8/20 answers met the full task requirements.
On q11, the citation numbers were valid, but the first-contact advice was
misleading. Keep the numbering check and add a separate check that the
cited passage supports the specific advice. The draft tool was called
zero times, so this run provides no evidence of its effectiveness.

A separate retrieval-only rerun found at least one supporting clause in
the top three passages for 14/16 answerable questions. Retain q08 and q09
as regression cases: retrieval missed the security-hotline instruction
and the first-day onboarding checklist.

M3 recorded 10/10 task successes and p50/p95 latency of 7,325/66,894 ms.
Week 20 recorded 8/20 and 13,202/47,367 ms. The question sets differed,
so these figures do not establish a performance change. M3 estimated
$0.00074860 per query; Week 20 cost was unmeasured. No live multi-agent
comparison was performed.