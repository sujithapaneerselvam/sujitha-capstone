# ADR: BrightPath architecture for Weeks 20–22

Decision: keep the single LangGraph agent with bounded policy lookup, citation checks and approval before side effects. The notebook comparison estimates 3 calls versus 8 for a two-step lookup-and-draft request; this is a call-count model, not measured production latency or accuracy.

A separate writer would have to receive the policy conditions and citations a second time. We keep them in one context and test retrieval and approvals separately. Revisit Tier 2 if independent corpus searches warrant parallelism. Consider Tier 3 only if a role must run persistently on its own schedule or has genuinely independent operational ownership.
