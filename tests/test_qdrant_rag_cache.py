from types import SimpleNamespace
from unittest.mock import MagicMock

from src.rag import qdrant_rag
from src.rag.cache import SemanticCache


def test_ask_rag_cache_hit_preserves_sources(tmp_path, monkeypatch):
    cache = SemanticCache(tmp_path / "cache.db")
    client = MagicMock()
    client.chat.completions.create.return_value = SimpleNamespace(
        choices=[SimpleNamespace(
            message=SimpleNamespace(content="Twenty days [HR_02].")
        )],
        usage=SimpleNamespace(prompt_tokens=12, completion_tokens=6),
    )
    retrieve = MagicMock(return_value=[{
        "chunk_id": "leave-23",
        "source_id": "HR_02",
        "text": "Eligible employees receive twenty days of annual leave.",
        "score": 1.0,
    }])

    monkeypatch.setattr(qdrant_rag, "_openai", lambda: client)
    monkeypatch.setattr(qdrant_rag, "embed_query", lambda question: [1.0, 0.0])
    monkeypatch.setattr(qdrant_rag, "retrieve", retrieve)

    kwargs = {
        "store": MagicMock(),
        "semantic_cache": cache,
        "kb_version": "test-v1",
    }
    cold = qdrant_rag.ask_rag("How much annual leave?", **kwargs)
    warm = qdrant_rag.ask_rag("How much annual leave?", **kwargs)

    assert cold["cache_hit"] is False
    assert warm["cache_hit"] is True
    assert warm["answer"] == cold["answer"]
    assert warm["sources"] == cold["sources"] == ["HR_02"]
    assert warm["chunk_ids"] == cold["chunk_ids"] == ["leave-23"]
    retrieve.assert_called_once()
    client.chat.completions.create.assert_called_once()