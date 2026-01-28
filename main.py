from __future__ import annotations

from pathlib import Path

from config import load_settings
from file_loader import load_documents
from chunker import chunk_documents
from embeddings import create_azure_client, embed_texts
from qdrant_store import create_qdrant_client, ensure_collection, upsert_vectors


def main() -> None:
    settings = load_settings()

    docs_folder = Path("ingest_these_docs")
    documents = load_documents(docs_folder)
    if not documents:
        print("No documents found in ingest_these_docs")
        return

    chunks = chunk_documents(documents, settings.chunk_size, settings.chunk_overlap)
    texts = [c["text"] for c in chunks]

    azure_client = create_azure_client(
        settings.azure_endpoint,
        settings.azure_api_key,
        settings.azure_api_version,
    )
    vectors = embed_texts(azure_client, settings.deployment_name, texts)

    qdrant_client = create_qdrant_client(settings.qdrant_url, settings.qdrant_api_key)
    ensure_collection(qdrant_client, settings.collection_name, len(vectors[0]))
    upsert_vectors(
        qdrant_client,
        settings.collection_name,
        vectors,
        chunks,
        settings.document_category,
        settings.embedding_model,
    )

    print(f"Uploaded {len(chunks)} chunks to Qdrant collection '{settings.collection_name}'.")


if __name__ == "__main__":
    main()
