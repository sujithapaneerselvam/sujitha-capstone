# ADR 0004 — Scoped tools for BrightPath policy questions and drafts

**Status:** Retrospective record of the implemented tool design, prepared for M4.  
**Author:** Sujitha Panneerselvam

## Context and decision

Give each tool one responsibility, a specific verb-first name, a typed input schema and a description stating when it should be used. Validate inputs before execution. Preserve the existing agent execution path and its defenses when a supervisor delegates a call to a worker. This applies the Week 13 design principles to the tools used in the M4 experiment.

| Tool | Inputs and responsibility | Limit |
|---|---|---|
| lookup_policy | A non-empty question; calls the policy API and returns an answer, citations and KB version. | Read-only with respect to business records. Repeating it can incur cost and produce different wording. |
| validate_citations | Answer and ordered source names; checks that numeric markers are present and within range. | A valid marker does not prove that the passage supports the claim. |
| prepare_email_draft | Recipient, non-empty body and non-empty source list; returns a structured, unsent draft. | Does not send, queue or authorize delivery. |

## Alternatives and trade-offs

A single lookup-and-send tool would combine retrieval with an external side effect and make failures harder to isolate. Keep those actions separate: a failed lookup must not authorize downstream delivery. Typed schemas reject malformed inputs, but a syntactically valid claim can still contradict the policy. Evaluate evidence support independently of marker validity. A future delivery tool would need separate approval and a way to prevent duplicate sends before automatic retries.

## Evidence and scope

The Week 21 offline guard preserved the supported draft and blocked the contradicted, failed-lookup and missing-lookup fixtures before the draft handler ran. This evidence is specific to the guarded Week 21 path; it is not a claim that the Week 20 baseline used in M4 implements the same check.

In M4 both architectures reused the existing tool handlers: 34/34 attempted executions succeeded for the single agent and 35/35 for the supervisor/worker variant. Both passed only 8/20 tasks. Track tool execution and answer quality separately. ADR 0005 records the resulting architecture decision.
