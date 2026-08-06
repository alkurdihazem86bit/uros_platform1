import os
import time
import json
import pickle
import logging
from pathlib import Path
from typing import Dict, List, Any, Tuple

import numpy as np
import torch
from transformers import AutoTokenizer, AutoModel

try:
    from optimum.onnxruntime import ORTModelForSequenceClassification
except Exception:
    ORTModelForSequenceClassification = None

import uros_core.config as cfg
from uros_core.decision.models import RetrievedChunk

logger = logging.getLogger("AdvancedHybridRetriever")

BM25_INDEX_PATH = "data/bm25_index.pkl"
CORPUS_CACHE_PATH = "data/bm25_corpus_cache.json"
EMBED_MODEL_ROOT = Path("model_cache_local")
EMBED_MODEL_NAME = os.getenv("CHROMA_EMBED_MODEL", "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2")

GENERIC_LABELS = {
    "نص مفهرس من ملف txt",
    "نص مفهرس من ملف",
    "نص مفهرس",
    "الغلاف والفهرس",
}

CHAPTER_HINTS = [
    ("الفصل الاول", "الفصل الأول"),
    ("الفصل الأول", "الفصل الأول"),
    ("الفصل الثاني", "الفصل الثاني"),
    ("الفصل الثالث", "الفصل الثالث"),
    ("الفصل الرابع", "الفصل الرابع"),
    ("الفصل الخامس", "الفصل الخامس"),
    ("الفصل السادس", "الفصل السادس"),
    ("الفصل السابع", "الفصل السابع"),
    ("الفصل الثامن", "الفصل الثامن"),
    ("المنهج", "الفصل الأول"),
    ("المنهج البحثي", "الفصل الأول"),
    ("عينة الدراسة", "الفصل الثاني"),
    ("العينة", "الفصل الثاني"),
    ("عدم المساواة بين الجنسين", "الفصل الثالث"),
    ("نظرية الدور الاجتماعي", "الفصل الثالث"),
    ("التحولات الرقمية", "الفصل الرابع"),
    ("التحولات الاقتصادية", "الفصل الخامس"),
    ("التوصيات", "الفصل الثامن"),
]

EXCLUDED_SECTIONS = {"title"}


class AdvancedHybridRetriever:
    def __init__(self, collection, corpus_chunks, corpus_metadata):
        self.collection = collection
        self.corpus_chunks = corpus_chunks or []
        self.corpus_metadata = corpus_metadata or []

        self.onnx_model_path = cfg.ONNX_RERANKER_PATH
        self.reranker_available = False
        self.tokenizer = None
        self.reranker = None
