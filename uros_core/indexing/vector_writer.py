import os
import re
import uuid
import chromadb
from chromadb.utils import embedding_functions
from typing import List
from uros_core.evidence_schema import SemanticEvidenceUnit

class VectorIndexWriter:
    def __init__(self, db_path=None, collection_name=None, model_name=None):
        self.db_path = db_path or os.environ.get("CHROMA_DB_PATH", "data/chroma")
        self.collection_name = collection_name or os.getenv("CHROMA_COLLECTION_NAME", "uros_collection")
        self.model_name = model_name or os.getenv("CHROMA_EMBED_MODEL", "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2")
        self.client = chromadb.PersistentClient(path=self.db_path)
        self.arabic_embedder = embedding_functions.SentenceTransformerEmbeddingFunction(model_name=self.model_name)
        self.collection = self.client.get_or_create_collection(
            name=self.collection_name,
            metadata={"hnsw:space": "cosine"}
        )

    def _extract_section_metadata(self, text: str) -> str:
        match = re.search(r"\[القسم الأكاديمي:\s*(.*?)\]", text)
        return match.group(1) if match else "غير محدد"

    def _flatten_metadata(self, unit: SemanticEvidenceUnit) -> dict:
        text_content = getattr(unit.content, "text", "")
        section_type = self._extract_section_metadata(text_content)
        return {
            "chunk_id": unit.chunk_id,
            "document_id": unit.document_id,
            "engine": unit.provenance.engine,
            "parent_heading": getattr(unit.context, "parent_heading", "") or "بدون عنوان",
            "logical_page": getattr(unit.spatial, "logical_page", 0),
            "content_type": getattr(unit.content, "type", "text"),
            "section_type": section_type
        }

    def write(self, units: List[SemanticEvidenceUnit], batch_size: int = 16):
        total = len(units)
        for start in range(0, total, batch_size):
            batch = units[start:start + batch_size]
            docs, metas, ids = [], [], []
            for u in batch:
                docs.append(u.content.text)
                metas.append(self._flatten_metadata(u))
                ids.append(f"{u.chunk_id}_{uuid.uuid4().hex[:6]}")
            self.collection.add(documents=docs, metadatas=metas, ids=ids)