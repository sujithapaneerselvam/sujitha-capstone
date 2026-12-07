# BrightPath: single-agent refactor

| Tool | When to use | Arguments | Role replaced |
|---|---|---|---|
| lookup_policy | Fetch current policy evidence for policy questions; skip for standalone arithmetic. | question: nonblank string | Evidence worker |
| prepare_email_draft (proposed) | Format an approved-to-use policy answer and its sources for review; creates no external send. | recipient: string, body: string, sources: list of strings | Draft worker |

Week 18 already has lookup_policy in the graph and a separate approval demo. For plain chat the agent can format its own response. To expose email drafts in the main graph, add a draft adapter to the existing approval workflow; the adapter is proposed, not deployed. Any eventual send must still pass recipient and body checks and human approval. Remove the supervisor and four cross-agent transfers. One agent retains the question, evidence and draft in one context.
