import pytest


@pytest.fixture
def bridge():
    module = pytest.importorskip(
        "src.retrieval.retrieval_bridge"
    )
    return module.RetrievalBridge()


def test_candidate_preserves_text_and_metadata(bridge):
    result = bridge.normalize_response(
        texts=["نص عربي"],
        metadatas=[{"page": 3}],
        distances=[0.25],
        source="canonical",
    )

    candidate = result["candidates"][0]

    assert candidate["text"] == "نص عربي"
    assert candidate["metadata"] == {"page": 3}
    assert candidate["distance"] == 0.25
    assert candidate["source"] == "canonical"


def test_score_is_separate_from_distance(bridge):
    result = bridge.normalize_response(
        texts=["text"],
        metadatas=[{}],
        distances=[0.4],
        scores=[0.8],
        source="canonical",
    )

    candidate = result["candidates"][0]

    assert candidate["distance"] == 0.4
    assert candidate["score"] == 0.8
    assert candidate["distance"] != candidate["score"]


def test_rerank_score_is_preserved(bridge):
    result = bridge.normalize_response(
        texts=["text"],
        metadatas=[{}],
        distances=[0.3],
        rerank_scores=[0.95],
        source="canonical",
    )

    assert result["candidates"][0]["rerank_score"] == 0.95


def test_empty_response_is_valid(bridge):
    result = bridge.normalize_response(
        texts=[],
        metadatas=[],
        distances=[],
        source="legacy",
    )

    assert result["candidates"] == []
    assert result["source"] == "legacy"
    assert result["fallback_used"] is False


def test_fallback_and_order_are_preserved(bridge):
    result = bridge.normalize_response(
        texts=["first", "second"],
        metadatas=[{"rank": 1}, {"rank": 2}],
        distances=[0.1, 0.2],
        fallback_used=True,
        source="legacy",
    )

    assert result["candidates"][0]["text"] == "first"
    assert result["candidates"][1]["text"] == "second"
    assert result["fallback_used"] is True
