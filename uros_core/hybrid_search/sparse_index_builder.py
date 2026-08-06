import json
import pickle
import chromadb
from rank_bm25 import BM25Okapi

CHROMA_PATH = "data/chroma_db"
COLLECTION_NAME = "arabic_academic_evidence"
BM25_INDEX_PATH = "data/bm25_index.pkl"
CORPUS_CACHE_PATH = "data/bm25_corpus_cache.json"

def build_bm25_index():
    print("🔨 بدء بناء فهرس BM25 (Sparse) من ChromaDB...")

    # 1. الاتصال بقاعدة البيانات الحالية
    client = chromadb.PersistentClient(path=CHROMA_PATH)
    collection = client.get_collection(name=COLLECTION_NAME)

    # استخراج كل الوحدات
    results = collection.get(include=["documents", "metadatas"], limit=10000)
    documents = results["documents"]
    metadatas = results["metadatas"]
    ids = results["ids"]

    if not documents:
        print("❌ قاعدة البيانات فارغة. قم بتشغيل معالج الوثائق أولاً.")
        return

    print(f"📦 تم استخراج {len(documents)} وحدة. جاري الفهرسة...")

    # 2. التقطيع اللفظي للغة العربية (Tokenization)
    tokenized_corpus = [doc.split() for doc in documents]

    # 3. بناء الفهرس
    bm25 = BM25Okapi(tokenized_corpus)

    # 4. الحفظ على القرص الصلب
    with open(BM25_INDEX_PATH, "wb") as f:
        pickle.dump(bm25, f)

    corpus_data = [
        {"id": ids[i], "text": documents[i], "metadata": metadatas[i]}
        for i in range(len(documents))
    ]
    with open(CORPUS_CACHE_PATH, "w", encoding="utf-8") as f:
        json.dump(corpus_data, f, ensure_ascii=False, indent=2)

    print(f"✅ تم بناء فهرس BM25 وحفظه في: {BM25_INDEX_PATH}")
    print(f"✅ تم حفظ بيانات الكوربس في: {CORPUS_CACHE_PATH}")

if __name__ == "__main__":
    build_bm25_index()