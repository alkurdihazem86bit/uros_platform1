import json
import pickle
import numpy as np
from typing import List, Dict, Any
import chromadb
from chromadb.utils import embedding_functions

CHROMA_PATH = "data/chroma_db"
COLLECTION_NAME = "arabic_academic_evidence"
BM25_INDEX_PATH = "data/bm25_index.pkl"
CORPUS_CACHE_PATH = "data/bm25_corpus_cache.json"

class HybridRetriever:
    """محرك الاسترجاع الهجين: يدمج BM25 مع MiniLM الموثوق (TRL 4)"""
    def __init__(self):
        self._load_dense_engine()
        self._load_sparse_engine()

    def _load_dense_engine(self):
        print("🔌 تهيئة المحرك الكثيف (MiniLM Baseline Engine)...")
        self.chroma_client = chromadb.PersistentClient(path=CHROMA_PATH)
        # العودة إلى النموذج المعتمد والمثبت كفاءته
        self.embedder = embedding_functions.SentenceTransformerEmbeddingFunction(
            model_name="sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
        )
        self.collection = self.chroma_client.get_collection(
            name=COLLECTION_NAME,
            embedding_function=self.embedder
        )

    def _load_sparse_engine(self):
        print("🔌 تهيئة المحرك المتناثر (BM25 Keyword Engine)...")
        with open(BM25_INDEX_PATH, "rb") as f:
            self.bm25 = pickle.load(f)
        with open(CORPUS_CACHE_PATH, "r", encoding="utf-8") as f:
            self.corpus = json.load(f)

    def search(self, query: str, top_k: int = 5) -> Dict[str, List[List[Any]]]:
        print(f"\n❓ استرجاع هجين للسؤال: '{query}'")

        # 1. البحث الكثيف (Dense)
        dense_results = self.collection.query(
            query_texts=[query],
            n_results=10,
            include=["documents", "metadatas"]
        )
        dense_docs = []
        if dense_results["documents"] and dense_results["documents"][0]:
            for i in range(len(dense_results["documents"][0])):
                dense_docs.append({
                    "id": dense_results["ids"][0][i],
                    "text": dense_results["documents"][0][i],
                    "metadata": dense_results["metadatas"][0][i]
                })

        # 2. البحث المتناثر (Sparse)
        tokenized_query = query.split()
        scores = self.bm25.get_scores(tokenized_query)
        top_indices = np.argsort(scores)[::-1][:10]
        sparse_docs = []
        for idx in top_indices:
            if scores[idx] > 0:
                sparse_docs.append(self.corpus[idx])

        # 3. الدمج بخوارزمية RRF الموزونة (Weighted RRF)
        fusion_scores: Dict[str, float] = {}
        doc_store: Dict[str, Dict] = {}
        k_penalty = 60

        # إعطاء الأولوية للنموذج الأقوى (MiniLM)
        dense_weight = 0.75
        sparse_weight = 0.25

        for rank, doc in enumerate(dense_docs):
            doc_id = doc["id"]
            fusion_scores[doc_id] = fusion_scores.get(doc_id, 0.0) + (dense_weight * (1.0 / (rank + k_penalty)))
            doc_store[doc_id] = doc

        for rank, doc in enumerate(sparse_docs):
            doc_id = doc["id"]
            fusion_scores[doc_id] = fusion_scores.get(doc_id, 0.0) + (sparse_weight * (1.0 / (rank + k_penalty)))
            if doc_id not in doc_store:
                doc_store[doc_id] = doc

        # 4. الترتيب والاستخراج
        sorted_ids = sorted(fusion_scores.items(), key=lambda x: x[1], reverse=True)
        final_texts, final_metas = [], []

        for doc_id, _ in sorted_ids[:top_k]:
            final_texts.append(doc_store[doc_id]["text"])
            final_metas.append(doc_store[doc_id]["metadata"])

        print(f"   ✅ تمت التصفية لـ {len(final_texts)} أدلة نهائية.")

        return {
            "documents": [final_texts],
            "metadatas": [final_metas]
        }