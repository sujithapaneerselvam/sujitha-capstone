from types import SimpleNamespace
from unittest.mock import MagicMock

from src.rag import qdrant_store
from src.pipeline.pipeline import ingest_or_update_source
from src.rag import cache as cache_module


def test_policy_update_invalidates_cached_answer(tmp_path, monkeypatch):
    cache = cache_module.SemanticCache(tmp_path / "cache.db")
    monkeypatch.setattr(cache_module, "open_semantic_cache", lambda: cache)

    source = "test_leave_policy.txt"
    version = "test-w10"
    vector = [1.0, 0.0]
    cache.store(vector, "How much leave?", "Old answer.", version,
                citations=[{"source": source}])
    assert cache.lookup(vector, kb_version=version)["answer"] == "Old answer."

    embed = MagicMock(return_value=vector)
    monkeypatch.setattr(qdrant_store, "embed_one", embed)

    qdrant = MagicMock()
    qdrant.count.return_value.count = 1
    store = SimpleNamespace(client=qdrant, collection="capstone_chunks_v2")

    result = ingest_or_update_source(
        store,
        source,
        "Updated leave policy: eligible employees receive twenty days "
        "of paid annual leave for each complete calendar year.",
    )

    assert result["ingested"] >= 1
    assert result["cache_cleared"] == 1
    qdrant.upsert.assert_called_once()
    written = qdrant.upsert.call_args.kwargs["points"]
    assert any("twenty days" in p.payload["text"].lower() for p in written)
    assert all(p.payload["source"] == source for p in written)
    assert all(p.payload["chunk_id"].startswith(source + "#") for p in written)
    assert embed.call_count == len(written)
    assert len(written) == result["ingested"]
    assert all(point.payload["source"] == source for point in written)
    assert cache.lookup(vector, kb_version=version) is None