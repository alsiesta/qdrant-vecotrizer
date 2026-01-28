# Drucklieb Qdrant Vectorizer

Ein einfacher Vectorizer für lokale Dokumente, der Embeddings über Azure OpenAI erzeugt und in Qdrant speichert.

## Features
- Laden von .txt, .md, .csv, .json, .pdf und .docx
- OCR-Fallback für gescannte PDFs (optional)
- Chunking mit Overlap
- Upload in Qdrant Collections

## Voraussetzungen
- Python 3.10+ empfohlen
- Qdrant Instanz (Cloud oder lokal)
- Azure OpenAI Embeddings Deployment

## Setup
1) Abhängigkeiten installieren:
   - `pip install -r requirements.txt`

2) `.env` anlegen (Beispiel: `.env.example` kopieren und anpassen)

3) Dokumente in `ingest_these_docs/` legen

4) Starten:
   - `python main.py`

## .env Variablen
Pflicht:
- `AZURE_OPENAI_ENDPOINT`
- `AZURE_OPENAI_API_KEY`
- `EMBEDDING_DEPLOYMENT_NAME`

Optional:
- `AZURE_OPENAI_API_VERSION` (Default: 2024-02-01)
- `EMBEDDING_MODEL` (Default: text-embedding-ada-002)
- `QDRANT_URL` (Default: http://localhost:6333)
- `QDRANT_API_KEY`
- `QDRANT_COLLECTION_NAME` (Default: documents)
- `CHUNK_SIZE` (Default: 1000)
- `CHUNK_OVERLAP` (Default: 200)
- `DOCUMENT_CATEGORY`

## OCR für PDFs (optional)
Für gescannte PDFs wird OCR genutzt, wenn keine Text-Extraktion möglich ist. Dafür werden zusätzlich benötigt:
- Python Pakete: `pdf2image`, `pytesseract`
- Systemtools: Poppler + Tesseract

Wenn OCR nicht verfügbar ist, wird bei gescannten PDFs ein Fehler ausgegeben.

## Hinweise
- Die Collection wird automatisch erstellt, falls sie noch nicht existiert.
- Die Vector-Dimension wird aus dem ersten Embedding abgeleitet.
