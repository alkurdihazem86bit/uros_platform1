import os
import time
import traceback
from pathlib import Path
from contextlib import asynccontextmanager

import chromadb
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from uros_core.retriever import AdvancedHybridRetriever

PROJECT_ROOT = Path(__file__).resolve().parents[2]
CHROMA_DB_DIR = str(PROJECT_ROOT / "data" / "chroma")
COLLECTION_NAME = os.environ.get("CHROMA_COLLECTION", "uros_collection")

collection = None
retriever = None


@asynccontextmanager
async def lifespan(app: FastAPI):
    global collection, retriever
    print(f"🚀 بدء تهيئة الخادم باستخدام المسار: {CHROMA_DB_DIR}")
    try:
        client = chromadb.PersistentClient(path=CHROMA_DB_DIR)
        collection = client.get_collection(COLLECTION_NAME)
        all_docs = collection.get()

        corpus_chunks = all_docs.get("documents", []) or []
        corpus_metadata = all_docs.get("metadatas", []) or []

        print(f"📊 collection.count() = {collection.count()}")
        print(f"📦 documents loaded = {len(corpus_chunks)}")

        if corpus_chunks:
            retriever = AdvancedHybridRetriever(collection, corpus_chunks, corpus_metadata)
            app.state.collection = collection
            app.state.retriever = retriever
            print("✅ الخادم جاهز للعمل.")
        else:
            app.state.collection = collection
            app.state.retriever = None
            print("⚠️ قاعدة البيانات متصلة لكنها فارغة.")
    except Exception as e:
        app.state.collection = None
        app.state.retriever = None
        print(f"❌ خطأ في الإقلاع: {e}")
        traceback.print_exc()

    yield
    print("🛑 إغلاق الخادم...")


app = FastAPI(lifespan=lifespan)


class SearchRequest(BaseModel):
    query: str
    mode: str = "full"
    retrieve_k: int = 5
    top_k: int = 2


@app.get("/health")
async def health():
    coll = getattr(app.state, "collection", None)
    ret = getattr(app.state, "retriever", None)

    if coll is None:
        return {"status": "unhealthy", "database": "disconnected"}
    if coll.count() == 0:
        return {"status": "degraded", "database": "empty"}
    if ret is None:
        return {"status": "degraded", "database": "connected", "retriever": "not_ready"}

    return {
        "status": "healthy",
        "database": "connected",
        "collection": COLLECTION_NAME,
        "count": coll.count(),
    }


@app.get("/health/warmup")
async def warmup_endpoint():
    ret = getattr(app.state, "retriever", None)
    if not ret:
        raise HTTPException(status_code=503, detail="Not Ready")

    start = time.time()
    texts, metas, dists = ret.get_raw_candidates("اختبار إحماء النظام", retrieve_k=2)
    _ = ret.rerank_candidates("اختبار", texts, metas, dists, top_k=1)
    return {"status": "Warmup Complete", "time_ms": round((time.time() - start) * 1000, 2)}


@app.post("/api/v1/search")
async def search(request: SearchRequest):
    coll = getattr(app.state, "collection", None)
    ret = getattr(app.state, "retriever", None)

    if coll is None:
        return {"results": [{"text": "[تنبيه حرج]: الخادم غير متصل بقاعدة البيانات."}]}

    if ret is None:
        return {"results": [{"text": "[تنبيه حرج]: محرك الاسترجاع غير جاهز."}]}

    try:
        db_count = coll.count()
        if db_count == 0:
            return {"results": [{"text": "[تنبيه حرج]: قاعدة البيانات متصلة ولكنها فارغة."}]}

        q = (request.query or "").strip()
        if not q:
            return {"results": [{"text": "[تنبيه]: نص الاستعلام فارغ."}]}

        retrieve_k = max(1, min(request.retrieve_k, db_count))
        top_k = max(1, min(request.top_k, retrieve_k))

        texts, metas, dists = ret.get_raw_candidates(
            q,
            retrieve_k=retrieve_k,
        )

        if not texts:
            return {"results": [{"text": "[تنبيه]: لم يتم العثور على نتائج مناسبة بعد تطبيق سياسة الاسترجاع الحالية."}]}

        if request.mode == "full":
            ranked = ret.rerank_candidates(
                q,
                texts,
                metas,
                dists,
                top_k=top_k,
            )
            if ranked:
                return {"results": ranked}

        base_results = []
        for text, meta, dist in zip(texts[:top_k], metas[:top_k], dists[:top_k]):
            base_results.append({
                "text": text,
                "meta": meta if isinstance(meta, dict) else {},
                "vector_dist": float(dist),
                "rerank_score": 0.0,
                "fallback": True,
            })

        return {"results": base_results}

    except Exception as e:
        traceback.print_exc()
        return {"results": [{"text": f"[تنبيه حرج]: خطأ داخلي في الخادم: {str(e)}"}]}