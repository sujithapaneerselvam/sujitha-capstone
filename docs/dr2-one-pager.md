# DR #2 — BrightPath Policy Assistant: Retrieval and KB Lifecycle

## 1. What we built

BrightPath answers employee policy questions using retrieved policy passages
and cites the evidence supplied to the model. At M2, the live pipeline used
`text-embedding-3-small`, Qdrant collection `capstone_chunks_v2`, and KB
version `v2.w10`. Dense retrieval and BM25 produced candidates; reciprocal
rank fusion combined their rankings, and a cross-encoder selected the final
three passages. We evaluated the full pipeline on 20 BrightPath questions.

## 2. Architecture decisions and trade-offs

- **Embedding model:** In W7, both OpenAI embedding models retrieved the
  expected source within the top 10 for all 16 questions with an expected
  source. We retained the small model because the large model showed no
  hit-rate advantage on this set. Finding the right document did not
  establish that the answer was correct.
- **Retrieval depth and ranking:** We supplied three reranked passages to
  the answer model. This limits how much evidence the model reads, but a
  required clause can be left out. We have not identified a BrightPath W9
  run that isolates the contribution of dense retrieval, BM25, or reranking.
- **Cache reuse and freshness:** Semantic caching allows similar questions
  to reuse an answer. Reuse is useful only while the answer and its evidence
  remain valid. The cache checks the KB version; the update path marks old
  chunks as deleted, writes replacements, and invalidates cached answers.

## 3. KPI evidence

| KPI | W6 baseline: recommended 300/30 run | W12 live evaluation | W6→W12 interpretation |
|---|---|---|---|
| Task success | Not scored; Q08 abstained despite an expected-document hit | Not scored | No task-success trend established |
| Grounded response rate | Not measured | Mean RAGAS faithfulness 0.8720; answer-level rate not measured | W12 provides a grounding baseline score |
| Hallucination rate | Not measured | Answer-level rate not measured | Cannot infer the rate from 1 − faithfulness |
| Retrieval hit rate | 16/16 answerable questions retrieved the expected document; 16/20 across the full set | Correct supporting chunk in top-k not measured | A document hit does not establish that the supporting clause was retrieved |
| Cost per query | $0.00008805 recorded per query ($0.001761 ÷ 20) | Not measured | W6 figure is recorded pipeline cost; no verified W12 comparison |
| Latency p50 / p95 | Mean 1,845.60 ms; percentiles not reported in the W6 snapshot | Percentiles not yet calculated | Compare only after recovering per-request timings for both runs |
| Latency | W6 mean: 1,845.60 ms; p50/p95 unavailable | W12 p50/p95 unavailable from identified evidence | No comparable latency trend established. |
W6 latency — run 1787823347 (300/30): Mean 1,845.60 ms across 20 questions. The original per-request timings were not located in the repository, so p50 and p95 are unavailable.

On the 20-question W12 run, answer relevance was 0.7108, context precision was 0.7417, and context recall was 0.5625. Context recall was the lowest of the four RAGAS scores. The broad expense question is the regression case for checking whether the relevant clause was absent from the initial candidates or dropped during reranking. Tool success and human escalation were N/A at M2.

## 4. Failure, defense, and next experiment

A broad business-expense question retrieved medical reimbursement evidence
and produced an off-topic answer. Naming the Travel and Expense Policy
retrieved the correct guidance. Keep the original wording as the regression
case: compare candidates before and after reranking to determine whether
the travel passage was absent from retrieval or dropped during selection.

In a later offline check, five tests passed. They verified cache behavior,
citation preservation, the mocked tombstone request, and invalidation of an
old answer after a policy update. They did not measure live W12 latency,
cost, or Qdrant write performance.

## 5. Evidence

[Retrieval ADR](adr/0003-retrieval-architecture.md) ·
[W7 embedding comparison](runs/week7-embedding.md) ·
[W12 KPI snapshot](kpi/wk12-snapshot.md) ·
[W12 debugging trace](kpi/wk12-debug-trace.md) ·
[Cache verification](../eval/logs/wk10-cache-lifecycle-verification.txt)