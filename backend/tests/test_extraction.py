import pytest
from backend.app.extraction import extract_txt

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


# ---------------------- PDF files ----------------------------------------


# ---------------------- Docx files ----------------------------------------
