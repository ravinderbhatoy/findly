# report lab allows creating pdf's
from docx import Document
from extraction import extract_docx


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


create_test_docx('./resume.docx')
print(extract_docx('./resume.docx'))
