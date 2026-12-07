# Week 19 refactor drill

One customer-support agent owns the request and chooses its next tool.

| Tool | Description |
|---|---|
| search_kb(query) | Find policy passages and return source references. |
| check_account(order_id) | Read the authenticated customer’s order status. |
| draft_reply(facts, sources) | Format the verified order details and cited policy into a reply for review. |

Removed: the supervisor and three separate lookup, account and reply roles. The same agent retains the order identity and evidence throughout; no worker must reconstruct the request from a hand-off.

| # | Task | Tier | Why |
|---|---|---|---|
| 1 | Answer HR questions from documents | 1 | Retrieve the policy and answer in one bounded sequence. |
| 2 | Generate three taglines and select one | 2 | One agent can fan out three independent drafts and rank them. |
| 3 | Research crawler operating all day on its own | 3 | The assigned scenario requires persistent autonomous work beyond one user turn. |
| 4 | Check order and explain refund policy | 1 | Two bounded lookups feed one answer. |
| 5 | Research, write, edit a report | 1 | Each step consumes the previous result. |
| 6 | Billing and support bots owned by independent teams | 3 | The roles have independent ownership and lifecycles. |
| 7 | Summarise a document and email it | 1 | Draft, approve, and send are sequential; an approval gate does not require another agent. |

BrightPath is Tier 1: each request ends after a bounded set of steps. One agent can call lookup_policy and present a draft through an approval workflow without delegating to autonomous workers.
