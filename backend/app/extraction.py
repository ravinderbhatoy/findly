from pathlib import Path
import pymupdf
from docx import Document


def extract_txt(file_path):
    path = Path(file_path)
    return path.read_text(encoding='utf-8')


def extract_pdf(file_path):
    with pymupdf.open(file_path) as document:
        page_texts = [page.get_text() for page in document]
    return '\n'.join(page_texts)


def extract_docx(file_path):
    doc = Document(file_path)
    return "\n".join(
        paragraph.text
        for paragraph in doc.paragraphs
        if paragraph.text
    )
