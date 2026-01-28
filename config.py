from __future__ import annotations

from dataclasses import dataclass
import os
from dotenv import load_dotenv


@dataclass
class Settings:
    azure_endpoint: str
    azure_api_key: str
    azure_api_version: str
    deployment_name: str
    embedding_model: str
    qdrant_url: str
    qdrant_api_key: str | None
    collection_name: str
    chunk_size: int
    chunk_overlap: int
    document_category: str | None


def load_settings(env_path: str | None = None) -> Settings:
    load_dotenv(env_path)

    azure_endpoint = os.getenv("AZURE_OPENAI_ENDPOINT", "").strip()
    azure_api_key = os.getenv("AZURE_OPENAI_API_KEY", "").strip()
    azure_api_version = os.getenv("AZURE_OPENAI_API_VERSION", "2024-02-01").strip()
    deployment_name = os.getenv("EMBEDDING_DEPLOYMENT_NAME", "").strip()
    embedding_model = os.getenv("EMBEDDING_MODEL", "text-embedding-ada-002").strip()
    qdrant_url = os.getenv("QDRANT_URL", "").strip() or "http://localhost:6333"
    qdrant_api_key = os.getenv("QDRANT_API_KEY", "").strip() or None
    collection_name = os.getenv("QDRANT_COLLECTION_NAME", "documents").strip()
    chunk_size = int(os.getenv("CHUNK_SIZE", "1000"))
    chunk_overlap = int(os.getenv("CHUNK_OVERLAP", "200"))
    document_category = os.getenv("DOCUMENT_CATEGORY") or None

    missing = []
    if not azure_endpoint:
        missing.append("AZURE_OPENAI_ENDPOINT")
    if not azure_api_key:
        missing.append("AZURE_OPENAI_API_KEY")
    if not deployment_name:
        missing.append("EMBEDDING_DEPLOYMENT_NAME")
    if missing:
        raise ValueError(f"Missing required env vars: {', '.join(missing)}")

    if chunk_overlap >= chunk_size:
        raise ValueError("CHUNK_OVERLAP must be smaller than CHUNK_SIZE")

    return Settings(
        azure_endpoint=azure_endpoint,
        azure_api_key=azure_api_key,
        azure_api_version=azure_api_version,
        deployment_name=deployment_name,
        embedding_model=embedding_model,
        qdrant_url=qdrant_url,
        qdrant_api_key=qdrant_api_key,
        collection_name=collection_name,
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        document_category=document_category,
    )
