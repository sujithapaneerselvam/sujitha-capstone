# Week 9 — BrightPath retrieval

BrightPath implemented dense retrieval plus BM25, followed by cross-encoder
reranking. A historical BrightPath run comparing dense-only, hybrid, and
hybrid-plus-reranking on the same questions has not been located. The size
of the W9 improvement is therefore unverified.

The [Week 12 snapshot](wk12-snapshot.md) reports the later full-pipeline
evaluation. See [ADR 0003](../adr/0003-retrieval-architecture.md) for
the architecture decision.