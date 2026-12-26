# ADR 0002 — BrightPath policy-answer API contract

**Status:** Retrospective record of the implemented interface, prepared for M4.  
**Author:** Sujitha Panneerselvam

## Context and decision

The BrightPath agent needs a stable way to request policy answers without depending on Qdrant, ranking code or the model client directly. Expose a typed HTTP interface in api/main.py. This document records the API boundary; the original Week 2 pipeline-foundation ADR describes async batching, retries, logging and persistence separately.

## Request and response

POST /ask accepts a JSON question, for example {"question":"What is the annual leave entitlement?"}. The use_cache query parameter defaults to true. The lookup_policy adapter sends POST /ask?use_cache=false so its policy lookup uses fresh retrieval.

The API returns answer text and metadata including citations, kb_version, cache_hit, retrieval_method, chunks_used, latency_ms and cost_usd. For a fresh M4 lookup, hybrid retrieval and reranking select up to three passages. The adapter exposes only answer, citations and kb_version to the agent. Ranked passage text is captured separately for evaluation; it is not a field that agent callers should expect in the tool result.

## Failure behavior and consequences

In the observed implementation some backend failures return HTTP 200 with an answer beginning with Error: or Service unavailable:. The adapter rejects these and empty answers; callers must not count HTTP 200 alone as successful retrieval. A missing cost estimate can appear as 0.0 in the API response. M4 therefore calculates estimated cost from attributable model usage records.

The HTTP boundary lets both M4 architectures reuse the same retrieval service. It adds a service dependency and requires callers to distinguish transport success from a usable answer. A future revision could add a structured error field or appropriate status codes while preserving compatibility with existing callers.

## Verification

The q01 uncached preflight returned three ranked passages. Rank 1 supported the annual entitlement; the evidence log recorded embedding and policy-generation usage. The separate agent smoke tests also recorded router usage.
