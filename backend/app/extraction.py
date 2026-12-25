from pathlib import Path
import pymupdf
from docx import Document


class InvalidFileFormat(Exception):
    """Raised when an uploaded file has an unsupported extension."""
    pass


def extract_txt(file_path: str) -> str:
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"File not found {path}")
    return path.read_text(encoding='utf-8')


def extract_pdf(file_path: str) -> str:
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"File not found {path}")
    with pymupdf.open(file_path) as document:
        page_texts = [page.get_text() for page in document]
    return '\n'.join(page_texts)


def extract_docx(file_path: str) -> str:
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"File not found {path}")
    doc = Document(file_path)
    return "\n".join(
        paragraph.text
        for paragraph in doc.paragraphs
        if paragraph.text
    )


def extract_content(file_path: str) -> str:
    content = None
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"File not found {path}")

    if path.suffix.endswith('.pdf'):
        content = extract_pdf(file_path)
    elif path.suffix.endswith('.txt'):
        content = extract_txt(file_path)
    elif path.suffix.endswith('.docx') or path.suffix.endswith('.doc'):
        content = extract_docx(file_path)
    else:
        raise InvalidFileFormat(f"Unsupported file {file_path}")
    return content
