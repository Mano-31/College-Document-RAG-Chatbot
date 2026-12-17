from io import BytesIO
from pypdf import PdfReader

def extract_pages(pdf_bytes: bytes, filename: str) -> list[dict]:
    """Extract selectable text page-by-page from an uploaded PDF."""
    reader = PdfReader(BytesIO(pdf_bytes))
    pages = []
    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""
        text = " ".join(text.split())
        if text:
            pages.append({"text": text, "source": filename, "page": page_number})
    return pages

def chunk_pages(pages: list[dict], chunk_size: int = 900, overlap: int = 150) -> list[dict]:
    """Split page text into overlapping chunks while retaining source metadata."""
    chunks = []
    for page in pages:
        text = page["text"]
        start = 0
        while start < len(text):
            end = min(start + chunk_size, len(text))
            piece = text[start:end].strip()
            if piece:
                chunks.append({
                    "text": piece,
                    "source": page["source"],
                    "page": page["page"]
                })
            if end == len(text):
                break
            start = max(0, end - overlap)
    return chunks
