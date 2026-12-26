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
**(b)** The writer's output is also empty — why is the writer **not** the bug?
**(c)** What single change to the run would make this reproducible for debugging **every time**?

## Part 2 — Choose the fix + reason about cost

**(a)** Name the **defense** that stops this cascade, and **where** it goes (which boundary).
**(b)** A different run makes **48 LLM calls** for a one-line question. You bucket cost by (agent,
tool) and the `research/search` row shows **40 calls**. What **failure mode** (W21) does that
suggest, and which **remediation** (max-iter / tool budget / plan-length cap) fits?
**(c)** Why can't you regression-test this agent by comparing exact output text — and what do you
compare instead?

## Part 3 — Apply to your capstone (M4 prep)

**(a)** Name **one** failure your capstone (or tool chain) can produce. Write the **5-step
workflow** for it: how you'd **reproduce**, **trace**, **isolate**, **fix**, and **verify**.
**(b)** Your **load-test** number: at what concurrency do you expect it to break, and what's your
**cost per 10k requests**? (Estimate — you'll confirm with real Locust in the lab.)

---

## What to submit
1. Part 1: the origin step + why + the reproducibility change.
2. Part 2: the defense + location, the cost-outlier diagnosis + remediation, and the
   regression-testing answer.
3. Part 3: the 5-step workflow for one capstone failure + your load/cost estimates.

## Done when…
- [ ] You localized the failure to its origin step (not the symptom).
- [ ] You named the defense, the cost diagnosis, and structural-equivalence regression.
- [ ] You wrote the 5-step workflow for one capstone failure + a load/cost estimate.

*Why this matters:* the lab consolidates M4 and preps DR #4. This drill is the debugging
reasoning behind it — **reproduce, trace to the origin, fix at the source.** Notebook 1's
`failure_stage` + record/replay and Notebook 2's guarded-run let you confirm your answers.
