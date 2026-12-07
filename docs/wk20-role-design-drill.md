# Week 20 — Role-design drill

Shared ownership: the Researcher and Writer both own search_web and draft. Missing ownership: nobody owns fact_check. The Editor's revise tool is extra; it is not a coverage gap.

| Role | Owns | Does not do | Hands off |
|---|---|---|---|
| Researcher | search_web, query_db | Write the report | Sends findings with provenance to Writer |
| Writer | draft, cite | Search or verify its own claims | Sends draft to Editor; delegates a fresh search to Researcher |
| Editor | revise, fact_check | Gather new sources or draft from scratch | Returns checked report; flags unsupported claims for correction |

A sequential pipeline fits because the report moves from evidence to draft to review. No shared search tool or swarm is needed.

BrightPath stays Tier 1. Lookup owns finding policy evidence; validate_citations owns checking marker numbers against an ordered list; prepare_email_draft owns formatting an unsent draft. Lookup does not draft email, marker checking does not establish factual grounding, and drafting cannot authorize delivery. For this bounded scope each needed capability has exactly one owner.
