"""
Centralized runtime configuration for U-ROS.
Location: uros_core/config.py
Purpose: Single source of truth for environment variables, thread limits,
         cache paths, and ChromaDB telemetry settings — must be imported
         BEFORE chromadb, torch, or transformers anywhere in the codebase.
"""
import os

os.environ.setdefault("OMP_NUM_THREADS", "4")
os.environ.setdefault("MKL_NUM_THREADS", "4")
os.environ.setdefault("TOKENIZERS_PARALLELISM", "false")

os.environ.setdefault("HF_HOME", "/app/.cache/huggingface")
os.environ.setdefault("TRANSFORMERS_CACHE", "/app/.cache/huggingface/transformers")
os.environ.setdefault("TORCH_HOME", "/app/.cache/torch")

os.environ.setdefault("PYTHONPATH", "/app")
os.environ.setdefault("ANONYMIZED_TELEMETRY", "False")

from chromadb.config import Settings  # noqa: E402

CHROMA_SETTINGS = Settings(
    anonymized_telemetry=False,
    allow_reset=False,
)

CHROMA_DB_PATH = os.getenv("CHROMA_DB_PATH", "./data/chroma")
CHROMA_COLLECTION_NAME = os.getenv("CHROMA_COLLECTION_NAME", "uros_collection")

ONNX_RERANKER_PATH = os.getenv("ONNX_RERANKER_PATH", "./models/onnx_cross_encoder_int8")

API_HOST = os.getenv("API_HOST", "0.0.0.0")
API_PORT = int(os.getenv("API_PORT", "8000"))