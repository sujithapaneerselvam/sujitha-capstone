# BrightPath: proposed supervisor and workers (paper design)

Example: prepare a sourced leave-policy email draft for review; no delivery is requested in this comparison.

| Role | Prompt sketch and decisions | Tools | What it adds |
|---|---|---|---|
| Supervisor | Identify the policy question, ask for evidence, then delegate drafting. Return the draft or identify unsupported facts. | Worker dispatch | Explicit routing, but duplicates the existing graph. |
| Evidence worker | Look up the policy and return the supporting clause and filename; flag missing evidence. | lookup_policy | A separately testable role; the retrieval tool already provides this boundary. |
| Draft worker | Use only the supported facts to prepare a cited email for review. | Draft formatting; no sending permission | A narrow writing context, at the price of passing evidence between roles. |

Supervisor → evidence worker → supervisor → draft worker → supervisor. Four agent-to-agent transfers; final synthesis is local to the supervisor. No worker runs independently after the request ends.
