from src.rag.cache import SemanticCache

VERSION = "v2.w10"
VECTOR = [1.0, 0.0]
CITATIONS = [{"source": "HR_02_Annual_Leave_Policy.txt"}]


def test_cache_round_trip_and_clear(tmp_path):
    cache = SemanticCache(tmp_path / "cache.db")
    assert cache.lookup(VECTOR, kb_version=VERSION) is None

    cache.store(
        query_vector=VECTOR,
        question="How much annual leave is provided?",
        answer="Twenty days.",
        kb_version=VERSION,
        citations=CITATIONS,
    )

    # The same question must not reuse an answer from another KB version.
    assert cache.lookup(VECTOR, kb_version="other-version") is None

    hit = cache.lookup(VECTOR, kb_version=VERSION)
    assert hit is not None
    assert hit["answer"] == "Twenty days."
    assert hit["citations"] == CITATIONS
    assert hit["similarity"] >= 0.95
    assert cache.stats()["total_hits"] == 1

    assert cache.clear() == 1
    assert cache.stats()["total_entries"] == 0
    assert cache.lookup(VECTOR, kb_version=VERSION) is None


def test_dissimilar_question_is_cache_miss(tmp_path):
    cache = SemanticCache(tmp_path / "cache.db")
    cache.store(VECTOR, "Leave policy?", "Twenty days.", VERSION, CITATIONS)

    assert cache.lookup([0.0, 1.0], kb_version=VERSION) is None
    assert cache.stats()["total_hits"] == 0