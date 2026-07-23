from pathlib import Path

def extract_text(path):
    suffix = Path(path).suffix.lower()
    if suffix == ".txt": return Path(path).read_text(encoding="utf-8", errors="ignore")
    if suffix == ".pdf":
        try:
            import pypdf
            return "\n".join(page.extract_text() or "" for page in pypdf.PdfReader(path).pages)
        except Exception: return "PDF text extraction unavailable; add pypdf for full parsing."
    if suffix == ".docx":
        try:
            from docx import Document
            return "\n".join(p.text for p in Document(path).paragraphs)
        except Exception: return "DOCX text extraction unavailable; add python-docx for full parsing."
    return ""
