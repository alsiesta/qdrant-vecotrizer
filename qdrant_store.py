from __future__ import annotations

from uuid import uuid4
from qdrant_client import QdrantClient
from qdrant_client.http.models import Distance, VectorParams, PointStruct


def create_qdrant_client(url: str, api_key: str | None) -> QdrantClient:
    return QdrantClient(url=url, api_key=api_key)


def ensure_collection(client: QdrantClient, name: str, vector_size: int) -> None:
    try:
        client.get_collection(name)
        return
    except Exception:
        pass

    client.create_collection(
        collection_name=name,
        vectors_config=VectorParams(size=vector_size, distance=Distance.COSINE),
    )


def upsert_vectors(
    client: QdrantClient,
    collection_name: str,
    vectors: list[list[float]],
    items: list[dict],
    document_category: str | None,
    embedding_model: str,
) -> None:
    points: list[PointStruct] = []
    for vector, item in zip(vectors, items):
        payload = {
            "text": item["text"],
            "source_path": item["source_path"],
            "chunk_index": item["chunk_index"],
            "embedding_model": embedding_model,
        }
        if document_category:
            payload["document_category"] = document_category
        points.append(PointStruct(id=str(uuid4()), vector=vector, payload=payload))

    if points:
        client.upsert(collection_name=collection_name, points=points)
