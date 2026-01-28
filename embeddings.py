from __future__ import annotations

from typing import Iterable
from openai import AzureOpenAI


def create_azure_client(azure_endpoint: str, azure_api_key: str, azure_api_version: str) -> AzureOpenAI:
    return AzureOpenAI(
        azure_endpoint=azure_endpoint,
        api_key=azure_api_key,
        api_version=azure_api_version,
    )


def _batch(iterable: list[str], size: int) -> Iterable[list[str]]:
    for i in range(0, len(iterable), size):
        yield iterable[i : i + size]


def embed_texts(client: AzureOpenAI, deployment_name: str, texts: list[str], batch_size: int = 64) -> list[list[float]]:
    vectors: list[list[float]] = []
    for batch in _batch(texts, batch_size):
        response = client.embeddings.create(model=deployment_name, input=batch)
        vectors.extend([item.embedding for item in response.data])
    return vectors
