import logging
from pathlib import Path
from typing import List, Tuple

import chromadb

logger = logging.getLogger("AdvancedHybridRetriever")

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_CHROMA_PATH = str(PROJECT_ROOT / "data" / "chroma")
DEFAULT_COLLECTION_NAME = "uros_collection"

INTENT_LEXICON = {
    "ar": {
        "objectives": ["أهداف الدراسة", "هدف الدراسة", "أهداف البحث", "تهدف الدراسة", "يهدف البحث", "غرض الدراسة"],
        "significance": ["أهمية الدراسة", "أهمية البحث", "مبررات الدراسة", "لماذا هذه الدراسة"],
        "methodology": ["منهج الدراسة", "منهجية البحث", "المنهج المتبع", "تصميم الدراسة"],
        "research questions": ["أسئلة الدراسة", "تساؤلات البحث", "ما تسعى الدراسة للإجابة عنه", "السؤال الرئيس", "السؤال الرئيسي", "مشكلة الدراسة", "تساؤلات الدراسة", "مشكلة البحث", "إشكالية"],
        "contribution": ["إسهام الدراسة", "مساهمة البحث", "أصالة الدراسة"],
        "limitations": ["حدود الدراسة", "قيود الدراسة", "معوقات الدراسة"],
        "results": ["نتائج الدراسة", "النتائج", "أبرز النتائج"],
        "current study": ["الدراسة الحالية", "هذه الدراسة", "الدراسة الراهنة"],
    }
}


class AdvancedHybridRetriever:
    def __init__(self, db_path: str | None = None, collection_name: str = DEFAULT_COLLECTION_NAME):
        self.db_path = db_path or DEFAULT_CHROMA_PATH
        self.collection_name = collection_name
        self.collection = None
        self.chroma_client = None

        try:
            self.chroma_client = chromadb.PersistentClient(path=self.db_path)
            self.collection = self.chroma_client.get_collection(name=self.collection_name)
            logger.info(
                "Connected to ChromaDB successfully: path=%s, collection=%s",
                self.db_path,
                self.collection_name,
            )
        except Exception as e:
            logger.error(
                "Failed to connect to ChromaDB: path=%s, collection=%s, error=%s",
                self.db_path,
                self.collection_name,
                e,
            )
            self.collection = None

    def detect_intent(self, query: str) -> dict:
        q = query.lower().strip()
        for lang, groups in INTENT_LEXICON.items():
            for intent, phrases in groups.items():
                if any(p in q for p in phrases):
                    return {"language": lang, "intent": intent}
        return {"language": "unknown", "intent": "general"}

    def _is_garbage_structural(self, text: str) -> bool:
        t = text.lower()

        if any(word in t[:100] for word in ["فهرس الموضوعات", "فهرس الجداول", "قائمة الأشكال"]):
            return True

        ref_indicators = ["مجلة", "المجلد", "العدد", "vol.", "pp.", "journal", "دار النشر"]
        if sum(1 for word in ref_indicators if word in t) >= 3:
            return True

        return False

    def get_raw_candidates(self, query: str, retrieve_k: int = 5) -> Tuple[List[str], List[dict], List[float]]:
        if not self.collection:
            return [], [], []

        intent_data = self.detect_intent(query)
        detected_intent = intent_data["intent"]

        top_k_limit = 8 if detected_intent != "general" else 10

        results = self.collection.query(
            query_texts=[query],
            n_results=100,
            include=["documents", "metadatas", "distances"],
        )

        raw_docs = results.get("documents", [[]])[0]
        raw_metas = results.get("metadatas", [[]])[0]
        raw_dists = results.get("distances", [[]])[0]

        processed_candidates = []

        for i in range(len(raw_docs)):
            chunk_text = raw_docs[i].strip()

            critical_keywords = ["تتحدد مشكلة", "الهدف الرئيسي", "السؤال الرئيس", "يهدف البحث", "إشكالية الدراسة"]
            is_critical = any(kw in chunk_text for kw in critical_keywords)

            if not is_critical and self._is_garbage_structural(chunk_text):
                continue

            chunk_meta = raw_metas[i] or {}
            raw_dist = raw_dists[i] if i < len(raw_dists) else 9999.0
            base_score = 1.0 / (1.0 + raw_dist)
            text_prefix = chunk_text[:200].lower()

            if detected_intent == "objectives" and any(w in text_prefix for w in ["أهداف", "هدف", "تهدف"]):
                base_score *= 2.0
            elif detected_intent == "research questions" and any(w in text_prefix for w in ["مشكلة", "سؤال", "تساؤل", "إشكالية"]):
                base_score *= 2.0
            elif detected_intent == "results" and any(w in text_prefix for w in ["نتائج", "توصلت", "خلصت"]):
                base_score *= 1.5

            processed_candidates.append({
                "text": chunk_text,
                "meta": chunk_meta,
                "score": base_score,
            })

        processed_candidates.sort(key=lambda x: x["score"], reverse=True)
        final_candidates = processed_candidates[:top_k_limit]

        texts = [c["text"] for c in final_candidates]
        metas = [c["meta"] for c in final_candidates]
        dists = [1.0 / c["score"] - 1.0 for c in final_candidates]

        return texts, metas, dists