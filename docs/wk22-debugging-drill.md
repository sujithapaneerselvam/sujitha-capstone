# AI-RAG · Week 22 — Activity: The Debugging Drill

> **Mandatory hands-on · ~35–45 min.** Debug like a professional: read a trace, reproduce the
> bug, localize it, and choose the fix. The habit: *reproduce first (record/replay), then trace
> to the origin — the symptom is late, the cause is earlier.*

Reference tools: **trace** (JSON-lines per step) · **record → replay** (deterministic
reproduction) · **failure stage** (first tool step with empty/bad output = the origin) · **cost
by (agent, tool)** · the **5-step workflow** (reproduce → trace → isolate → fix → verify).

---

## Part 1 — Read a trace and localize the failure

Here is a trace from a failing multi-agent run (question: *"what is the travel policy?"*):

```
{"step":0,"agent":"supervisor","action":"plan","output":"research then write"}
{"step":1,"agent":"research","tool":"search","output":""}
{"step":2,"agent":"writer","tool":"draft","output":""}
{"step":3,"agent":"supervisor","action":"finalize","output":""}
```

**(a)** Which **step** is the failure origin, and why?
Step 1 (research/search) is the failure origin. Step 0 produced the plan research then write, but the search returned an empty string instead of policy evidence. This is the first failed handoff; the trace alone does not explain why the search returned nothing.
**(b)** The writer's output is also empty — why is the writer **not** the bug?
In the successful run, the writer received “20 vacation days per year” and produced an answer. In the failing run, it received nothing. Its empty draft is the downstream symptom. The trace does not establish why search returned nothing.
**(c)** What single change to the run would make this reproducible for debugging **every time**?
Record the failing decisions and replay them with the same offline tool behavior. In Exercise 2, replay produced '' and identified step 1 again

## Part 2 — Choose the fix + reason about cost

**(a)** Name the **defense** that stops this cascade, and **where** it goes (which boundary).
Add a check at the boundary between research and writing. Before calling the writer, verify that research returned usable findings. If the findings are empty, stop and report BLOCKED: no research findings — escalate. In Notebook 2, this blocked the empty-input case while the valid-input case still returned “20 vacation days per year.”
**(b)** A different run makes **48 LLM calls** for a one-line question. You bucket cost by (agent,
tool) and the `research/search` row shows **40 calls**. What **failure mode** (W21) does that
suggest, and which **remediation** (max-iter / tool budget / plan-length cap) fits?
research/search accounts for 40 of 48 calls (83.3%). That suggests a repeated-search or retry loop. I would inspect the search arguments and results to see whether the agent kept asking the same question without making progress. I would set a per-request search-call budget that stops further searches when exhausted. This targets the tool responsible for the excess calls.
**(c)** Why can't you regression-test this agent by comparing exact output text — and what do you
compare instead?
Exercise 4 returned structural match: True: the run followed the expected supervisor → research/search → writer/draft → supervisor sequence. This checks the handoffs even when answer wording changes. A failing run can follow the same sequence, so I also check the tool outputs and the final behavior. In the guarded example, empty research produced BLOCKED: no research findings — escalate, while valid research still produced “20 vacation days per year.”

## Part 3 — Apply to your capstone (M4 prep)

**(a)** Name **one** failure your capstone (or tool chain) can produce. Write the **5-step
workflow** for it: how you'd **reproduce**, **trace**, **isolate**, **fix**, and **verify**.
| Step | What I did |
|---|---|
| **Reproduce** | I used a scripted model to request a policy lookup followed by an email draft. I made the lookup raise `ConnectionRefusedError` so the same failure could be repeated offline. |
| **Trace** | The Week 20 graph recorded the failed lookup, yet the draft handler still ran once and produced an unsent draft. |
| **Isolate** | The lookup failure explained the missing evidence. A separate defect explained the draft: the graph allowed drafting without first checking for supporting policy text. |
| **Fix** | I added a guard before the draft handler. If the latest lookup failed or supplied no supporting passage, the graph stopped with `unsupported_draft`. |
| **Verify** | With the same failed lookup, draft-handler calls fell from **1 to 0**. In the supported control, the handler still ran **once**. No email was sent. |

Evidence: [Failed lookup before/after](../eval/logs/wk21-failed-lookup.txt) · [Supported draft control](../eval/logs/wk21-draft-after.txt)
**(b)** Your **load-test** number: at what concurrency do you expect it to break, and what's your
**cost per 10k requests**? (Estimate — you'll confirm with real Locust in the lab.)
Concurrency: My starting hypothesis is that BrightPath may begin to slow down around 10 concurrent users. This is a test prediction; live capacity is still unmeasured. I will test at 1, 5, 10, and 20 users and compare p95 latency and error rate. Separately, the notebook simulation showed 0% errors at 20 users and 9.3% at 45 users; those are simulation results, not BrightPath measurements.

Cost per 10,000 requests: Week 18 estimated $0.00074860 per query from recorded usage across five policy and five arithmetic requests. At the same workload mix and rates, 10,000 × $0.00074860 ≈ $7.49. The notebook’s $30 example uses a different assumed price of $0.003 per request.
---

## What to submit
1. Part 1: the origin step + why + the reproducibility change.
2. Part 2: the defense + location, the cost-outlier diagnosis + remediation, and the
   regression-testing answer.
3. Part 3: the 5-step workflow for one capstone failure + your load/cost estimates.

## Done when…
- [X] You localized the failure to its origin step (not the symptom).
- [X] You named the defense, the cost diagnosis, and structural-equivalence regression.
- [X] You wrote the 5-step workflow for one capstone failure + a load/cost estimate.

*Why this matters:* the lab consolidates M4 and preps DR #4. This drill is the debugging
reasoning behind it — **reproduce, trace to the origin, fix at the source.** Notebook 1's
`failure_stage` + record/replay and Notebook 2's guarded-run let you confirm your answers.
