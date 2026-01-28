from __future__ import annotations

from pathlib import Path

from docx import Document
from pypdf import PdfReader

try:
    from pdf2image import convert_from_path
    import pytesseract
except Exception:  # optional OCR deps
    convert_from_path = None
    pytesseract = None


SUPPORTED_EXTENSIONS = {".txt", ".md", ".csv", ".json", ".pdf", ".docx"}


def _read_text_file(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="ignore").strip()


def _read_pdf(path: Path) -> str:
    reader = PdfReader(str(path))
    parts: list[str] = []
    for page in reader.pages:
        page_text = page.extract_text() or ""
        if page_text:
            parts.append(page_text)
    text = "\n".join(parts).strip()
    if text:
        return text
    return _ocr_pdf(path)


def _ocr_pdf(path: Path) -> str:
    if convert_from_path is None or pytesseract is None:
        raise RuntimeError(
            "OCR dependencies missing. Install 'pdf2image' and 'pytesseract' and ensure "
            "Poppler + Tesseract are available on PATH."
        )
    images = convert_from_path(str(path))
    parts: list[str] = []
    for image in images:
        text = pytesseract.image_to_string(image)
        if text.strip():
            parts.append(text)
    return "\n".join(parts).strip()


def _read_docx(path: Path) -> str:
    doc = Document(str(path))
    parts = [p.text for p in doc.paragraphs if p.text.strip()]
    return "\n".join(parts).strip()


def load_documents(folder: Path) -> list[dict]:
    if not folder.exists() or not folder.is_dir():
        raise FileNotFoundError(f"Folder not found: {folder}")

    documents: list[dict] = []
    for path in sorted(folder.rglob("*")):
        if not path.is_file():
            continue
        ext = path.suffix.lower()
        if ext not in SUPPORTED_EXTENSIONS:
            continue
        if ext in {".txt", ".md", ".csv", ".json"}:
            text = _read_text_file(path)
        elif ext == ".pdf":
            text = _read_pdf(path)
        elif ext == ".docx":
            text = _read_docx(path)
        else:
            text = ""
        if not text:
            continue
        documents.append({"text": text, "source_path": str(path)})

    return documents
