# ADR 0001 — Capstone Framing: Knowledge Assistant

- **Status:** Accepted — v3 (M3)
- **Date:** Week 1; revised in Weeks 8 and 18
- **Decider:** Sujitha Panneerselvam

## Context
We are building a Q&A assistant over a small document corpus. The knowledge lives in
documents that can change, answers must be trustworthy, and we must be able to show where
each answer came from. We are building it one piece at a time over 30 weeks.

## Decision
We will build a **Retrieval-Augmented Generation (RAG)** system, framed by the Solution
Framing Canvas:

| Field | Choice (v1) |
|-------|-------------|
| Inputs | Document corpus + user questions |
| Tools | Retrieval + a single LLM call |
| Memory | None in v1 (added later) |
| Outputs | A grounded answer with citations |
| Autonomy | Suggest only — no destructive actions |
| Decision boundaries | Answer only from the provided documents |
| Success metrics | Grounded response · hallucination rate · task success |

## Consequences
- Fresh, private, *citable* answers without retraining a model.
- v1 is deliberately small and safe: suggest-only, answers only from our documents.
- We are *not* fine-tuning (facts change) and *not* using long-context at scale (cost).


## Week 8 decision: production-style ingestion and controlled PII scrubbing

### Context

The earlier indexing process worked for the capstone's text corpus but did
not provide a complete ingestion path for multiple document formats,
structured metadata, or auditable PII handling.

The initial Week 8 Presidio configuration used a broad entity set. It
incorrectly identified policy dates, durations, accrual rates, deadlines, and
locations as sensitive data. As a result, useful facts were replaced with
`<DATE_TIME>` and `<LOCATION>`, reducing the quality of content available for
retrieval and answer generation.

### Decision

The capstone will use the following ingestion sequence:

1. Parse supported documents.
2. Split content using recursive chunking.
3. Detect and scrub configured PII.
4. Enrich every chunk with metadata.
5. Create embeddings.
6. Upsert the chunks into Qdrant.

The Week 8 data is stored in a versioned Qdrant collection named
`capstone_chunks_v2`. The Week 7 collection is retained as a baseline and
rollback option.

The Presidio entity allowlist is restricted to:

- `PERSON`
- `EMAIL_ADDRESS`
- `PHONE_NUMBER`
- `IBAN_CODE`
- `CREDIT_CARD`

Explicit regular expressions are also used for:

- Email addresses
- Phone numbers
- Employee identifiers

Each Qdrant payload records metadata including the chunk identifier, source,
document type, section path, page, date, language, version, ingestion
timestamp, text, and PII detection count.

### Rationale

A restricted allowlist protects common personal identifiers while preserving
business-policy facts required by the RAG application. Versioning the Qdrant
collection makes comparison, rollback, and controlled migration possible.

Regular expressions provide deterministic handling for well-defined
identifiers, while Presidio provides broader named-entity detection. Neither
method is treated as complete proof that a document is free of PII.

### Consequences

#### Positive

- Important policy durations, dates, rates, and locations are preserved.
- The ingestion process supports richer metadata and multiple document
  formats.
- PII detection can be audited using the stored detection count.
- The Week 7 and Week 8 collections can be compared independently.
- The Week 8 evaluation retained 16/16 expected-source hits.

#### Limitations

- Zero detection flags does not prove that the corpus contains no PII.
- Presidio may overextend entity boundaries, as observed in the synthetic
  PERSON test.
- Some chunks contain headings without enough supporting content.
- PII configuration changes require rebuilding the collection.
- Manual audits and synthetic adversarial tests remain necessary.

### Validation

The corrected pipeline ingested 12 files and produced 313 chunks.

The initial configuration produced 103 detection events across 52 chunks,
including harmful false positives. After restricting the entity allowlist and
rebuilding the collection, the corpus produced zero detection events, and a
manual sample found no visible PII.

A synthetic test successfully detected and scrubbed PERSON, EMAIL, and PHONE
values. The Week 8 golden-set evaluation produced 16/20 reported hits, equal
to 16/16 among questions with expected sources.

## Week 18 decision (v3 / M3) — Selective policy retrieval and guarded writes

BrightPath will use `lookup_policy` when an answer depends on company
policy. The LangGraph agent may answer self-contained arithmetic directly.
In the ten-question routing check, all five policy questions used retrieval
and all five arithmetic questions skipped it. This evaluation exercised
the BrightPath policy collection, not routing across multiple corpora.

| Failure addressed | Decision | Evidence and limit |
|---|---|---|
| Instructions or conflicting claims inside policy passages | Treat passages as reference material and require citations for policy claims. | In S2 and S4, BrightPath used the supplied policy evidence. These generation tests did not verify document authenticity at ingestion. |
| A proposed email has an unlisted recipient | In the approval demo, check the recipient allow-list before the simulated send, even after approval. | The S3 handler test passed. The notebook scenario and handler test are separate; together they do not prove an end-to-end email path in the live graph. |
| An outgoing email body contains a disallowed link | Check the proposed body before the simulated send. | The demo filter covers HTTP(S) links. It does not detect every way sensitive content could be included. |

We retain selective retrieval because it avoided five unnecessary policy
lookups while answering all ten evaluated tasks correctly. The sample is
small: it does not establish a 100% success rate on arbitrary questions.
We retain the approval, recipient, and body checks for simulated email.
A citation alone does not establish that a document is authentic.

[Routing review](../wk18-routing-check.md) ·
[Defense evidence](../wk18-injection-tests/README.md) ·
[M3 KPI snapshot](../kpi/wk18-snapshot.md)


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

Evidence: [Week 20 KPI snapshot](../kpi/wk20-snapshot.md).
## Week 21 — Require policy evidence before drafting

Keep one BrightPath graph agent. In the Week 21 path, allow a policy email
draft only when the latest successful lookup supplies a cited passage that
supports the proposed wording. A valid citation number alone is insufficient.

In offline tests, the guard preserved the supported draft and blocked three
unsupported proposals: a contradicted claim, a failed lookup, and a draft
requested before lookup. The existing iteration limit also stopped repeated
lookups after three calls in both graphs; Week 21 added no duplicate detection.

The guard checks one cited statement using exact passage text or a reviewed
shortened wording. General paraphrase verification and multi-agent deadlock
detection were not tested. Drafts remain unsent.

[Week 21 verification](../kpi/wk21-snapshot.md)