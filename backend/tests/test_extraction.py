import pytest
from reportlab.pdfgen import canvas
from docx import Document
from backend.app.extraction import (
    extract_txt,
    extract_docx,
    extract_pdf,
    extract_content
)
from pathlib import Path
from backend.app.extraction import InvalidFileFormat


def test_unsupported_file(tmp_path):
    file_path = Path((tmp_path/'unsupported_format.mp3'))
    file_path.touch()

    with pytest.raises(InvalidFileFormat):
        extract_content(file_path)


def test_content_extract(tmp_path):
    (tmp_path/'text.txt').write_text('text content')
    text_path = (tmp_path/'text.txt')
    pdf_path = (tmp_path/'document.pdf')
    docx_path = (tmp_path/'document.docx')

    create_test_pdf(pdf_path)
    create_test_docx(docx_path)

    assert extract_content(text_path).strip() == 'text content'
    assert extract_content(pdf_path).strip() == 'Hello Findly!'
    expected = "\n".join([
        "Findly Test Document",
        "This is a sample document for testing text extraction.",
        "Skills",
        "Python, Django, Go",
    ])
    assert extract_content(docx_path).strip() == expected

# ---------------------- Text files ----------------------------------------


def test_text_file_extraction(tmp_path):
    dir1 = tmp_path / 'dir1'
    dir1.mkdir()

    (dir1 / 'text1.txt').write_text('text from file1')

    content = """
    The quick brown fox jumps,
    over the lazy dog.
    """
    (dir1 / 'text2.txt').write_text(content)

    result = extract_txt(dir1/'text1.txt')
    assert result == 'text from file1'

    result = extract_txt(dir1/'text2.txt')
    assert result == content


def test_file_not_found_error(tmp_path):
    not_exist = tmp_path / "doesnotexist.txt"

    with pytest.raises(FileNotFoundError):
        extract_txt(not_exist)

    not_exist = tmp_path / "doesnotexist.pdf"
    with pytest.raises(FileNotFoundError):
        extract_pdf(not_exist)

    not_exist = tmp_path / "doesnotexist.docx"
    with pytest.raises(FileNotFoundError):
        extract_docx(not_exist)


# ---------------------- PDF files ----------------------------------------

def create_test_pdf(path):
    pdf = canvas.Canvas(str(path))
    pdf.drawString(100, 750, "Hello Findly!")
    pdf.save()


def test_pdf_file_extraction(tmp_path):
    pdf_path = tmp_path / 'test.pdf'

    create_test_pdf(pdf_path)
    assert pdf_path.exists()

    result = extract_pdf(pdf_path)
    assert result.strip() == 'Hello Findly!'


# ---------------------- Docx files ----------------------------------------
def create_test_docx(path):
    document = Document()

    document.add_heading("Findly Test Document", level=1)

    document.add_paragraph(
        "This is a sample document for testing text extraction."
    )

    document.add_heading("Skills", level=2)
    document.add_paragraph("Python, Django, Go")

    table = document.add_table(rows=2, cols=2)

    table.cell(0, 0).text = "Language"
    table.cell(0, 1).text = "Experience"

    document.save(str(path))


def test_extract_docx(tmp_path):
    docx_path = tmp_path / "resume.docx"
    create_test_docx(docx_path)
    assert docx_path.exists()

    expected = "\n".join([
        "Findly Test Document",
        "This is a sample document for testing text extraction.",
        "Skills",
        "Python, Django, Go",
    ])
    assert extract_docx(docx_path) == expected
