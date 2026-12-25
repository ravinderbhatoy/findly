import pytest
from backend.app.scanner import scan_directory_recursive


# tmp_path -> creates a temporory directory for the test
def test_directory_does_not_exist(tmp_path):
    # we are locating a path that doesn't exist
    path = tmp_path / 'does_not_exist'
    # our code should raise an exception
    with pytest.raises(FileNotFoundError):
        scan_directory_recursive(path)


def test_path_is_a_file(tmp_path):
    file = tmp_path / "example.txt"
    file.write_text("Hello")

    with pytest.raises(NotADirectoryError):
        scan_directory_recursive(file)


def test_empty_directory(tmp_path):
    assert scan_directory_recursive(tmp_path) == []


def test_scan_nested_directories(tmp_path):
    (tmp_path / "resume.pdf").write_text("resume")
    (tmp_path / "notes.txt").write_text("notes")

    college = tmp_path / "college"
    college.mkdir()
    (college / "assignment.docx").write_text("assignment")

    semester = college / "semester"
    semester.mkdir()
    (semester / "result.pdf").write_text("results")

    result = scan_directory_recursive(tmp_path)
    assert len(result) == 4

    names = {file['name'] for file in result}
    assert names == {
        "resume.pdf",
        "notes.txt",
        "assignment.docx",
        "result.pdf"
    }
