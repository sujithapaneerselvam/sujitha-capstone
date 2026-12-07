## Week 20 — One agent with scoped tools

Keep the existing BrightPath graph and add validate_citations for numbered-reference checks and prepare_email_draft for a structured unsent draft. The existing lookup_policy owns retrieval. Drafting does not grant permission to deliver email. A well-formed citation can still point to a passage that fails to support the answer.

After evaluation, replace this paragraph with: run ID; tool calls by name; observed task success, cost and latency versus M3; one concrete failure or limitation; and the decision to keep, revise or remove each new tool. Append the finished section to docs/adr/0001-capstone-framing.md.

Decision: retain one BrightPath agent with specialized tools. In wk20-v2, all 30 attempted tool calls succeeded: 19 policy lookups and 11 citation checks. However, only 8/20 answers met the full task requirements. On q11, the citation numbering was valid even though the first-contact guidance was misleading. The next improvement is to check whether the cited passage supports the specific advice in the answer.

The separate retrieval-only rerun found supporting evidence for 14/16 answerable questions. Keep q08 and q09 as regression cases: retrieval missed the security-hotline instruction and the first-day onboarding checklist. The email-draft tool was not exercised by this golden set. No multi-agent comparison was run, and cost per query was unmeasured for wk20-v2.
