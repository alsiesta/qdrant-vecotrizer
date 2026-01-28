from __future__ import annotations


def chunk_text(text: str, chunk_size: int, chunk_overlap: int) -> list[str]:
    if chunk_size <= 0:
        raise ValueError("chunk_size must be > 0")
    if chunk_overlap < 0:
        raise ValueError("chunk_overlap must be >= 0")

    chunks: list[str] = []
    start = 0
    text_len = len(text)

    while start < text_len:
        end = min(start + chunk_size, text_len)
        chunk = text[start:end].strip()
        if chunk:
            chunks.append(chunk)
        if end == text_len:
            break
        start = end - chunk_overlap

    return chunks


def chunk_documents(docs: list[dict], chunk_size: int, chunk_overlap: int) -> list[dict]:
    items: list[dict] = []
    for doc in docs:
        chunks = chunk_text(doc["text"], chunk_size, chunk_overlap)
        for i, chunk in enumerate(chunks):
            items.append(
                {
                    "text": chunk,
                    "source_path": doc["source_path"],
                    "chunk_index": i,
                }
            )
    return items
