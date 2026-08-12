from src.retrieval.retriever import (
    AdvancedHybridRetriever as RerankingRetriever,
)
from src.retrieval.vector_store import (
    AdvancedHybridRetriever as IntentRetriever,
)


class FakeCollection:
    def __init__(self, documents=None, metadatas=None, distances=None):
        self.documents = documents or []
        self.metadatas = metadatas or []
        self.distances = distances or []
        self.calls = []

    def query(self, **kwargs):
        self.calls.append(kwargs)
        return {
            "documents": [self.documents],
            "metadatas": [self.metadatas],
            "distances": [self.distances],
        }


def rows(count=12):
    return (
        [f"document-{i}" for i in range(count)],
        [{"id": i} for i in range(count)],
        [float(i + 1) for i in range(count)],
    )


def test_vector_store_empty_collection():
    instance = object.__new__(IntentRetriever)
    instance.collection = None

    assert instance.get_raw_candidates("سؤال عام", retrieve_k=5) == (
        [],
        [],
        [],
    )


def test_vector_store_general_contract():
    documents, metadatas, distances = rows()
    collection = FakeCollection(documents, metadatas, distances)

    instance = object.__new__(IntentRetriever)
    instance.collection = collection

    texts, metas, dists = instance.get_raw_candidates(
        "سؤال عام",
        retrieve_k=5,
    )

    assert len(texts) == len(metas) == len(dists)
    assert len(texts) <= 10
    assert collection.calls[0]["n_results"] == 100


def test_vector_store_intent_contract():
    documents = [
        "أهداف الدراسة ومنهجية البحث",
        "نتائج عامة",
        "معلومات أخرى",
    ]
    metadatas = [{"section": "objectives"}] * 3
    distances = [0.1, 0.2, 0.3]
    collection = FakeCollection(documents, metadatas, distances)

    instance = object.__new__(IntentRetriever)
    instance.collection = collection

    texts, metas, dists = instance.get_raw_candidates(
        "ما أهداف الدراسة؟",
        retrieve_k=5,
    )

    assert texts
    assert len(texts) == len(metas) == len(dists)
    assert "أهداف الدراسة" in texts[0]


def test_reranking_retriever_contract():
    documents, metadatas, distances = rows(3)
    collection = FakeCollection(documents, metadatas, distances)

    instance = object.__new__(RerankingRetriever)
    instance.collection = collection
    instance.corpus_chunks = []
    instance.corpus_metadata = []

    texts, metas, dists = instance.get_raw_candidates(
        "query",
        retrieve_k=3,
    )

    assert texts == documents
    assert metas == metadatas
    assert dists == distances
    assert collection.calls[0]["n_results"] == 3


def test_reranking_filter_fallback():
    documents, metadatas, distances = rows(3)

    class FilterFallbackCollection(FakeCollection):
        def query(self, **kwargs):
            self.calls.append(kwargs)

            if "where" in kwargs:
                return {
                    "documents": [[]],
                    "metadatas": [[]],
                    "distances": [[]],
                }

            return {
                "documents": [documents],
                "metadatas": [metadatas],
                "distances": [distances],
            }

    collection = FilterFallbackCollection(
        documents,
        metadatas,
        distances,
    )

    instance = object.__new__(RerankingRetriever)
    instance.collection = collection
    instance.corpus_chunks = []
    instance.corpus_metadata = []

    result = instance.get_raw_candidates(
        "query",
        retrieve_k=3,
        where={"section": "missing"},
    )

    assert result == (documents, metadatas, distances)
    assert len(collection.calls) == 2
    assert collection.calls[0]["where"] == {"section": "missing"}
    assert "where" not in collection.calls[1]


def test_reranking_without_model():
    instance = object.__new__(RerankingRetriever)
    instance.reranker = None
    instance.tokenizer = None

    result = instance.rerank_candidates(
        "query",
        ["text-1", "text-2"],
        [{"id": 1}, {"id": 2}],
        [0.1, 0.2],
        top_k=1,
    )

    assert len(result) == 1
    assert result[0]["text"] == "text-1"
    assert result[0]["rerank_score"] == 0.0