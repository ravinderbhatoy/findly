from datetime import datetime
import os
from pathlib import Path
import warnings


def scan_directory(directory: str | Path) -> list[dict[str, str | int | datetime]]:
    """Return basic metadata for visible regular files under a directory.

    Symlinks are skipped so traversal stays within the selected tree. Files or
    directories that cannot be read are reported and skipped.
    """
    root = Path(directory).expanduser()
    if not root.exists():
        raise FileNotFoundError(f"Directory does not exist: {root}")
    if not root.is_dir():
        raise NotADirectoryError(f"Path is not a directory: {root}")

    files = []

    def report_walk_error(error):
        warnings.warn(f"Could not scan directory entry: {error}", RuntimeWarning)

    # os.walk() -> Traverse all branch of specified path
    # followlinks -> ignore symlinks
    for current_dir, directory_names, file_names in os.walk(
        root, followlinks=False, onerror=report_walk_error
    ):
        current_path = Path(current_dir)

        # Do not descend through symlinked or hidden directories.
        directory_names[:] = [
            name for name in directory_names
            if not (current_path / name).is_symlink() and not name.startswith(".")
        ]

        for name in file_names:
            # ignore hidden files
            if name.startswith('.'):
                continue
            file_path = current_path / name
            try:
                if file_path.is_symlink():
                    continue
                stats = file_path.stat()
            except OSError as error:
                warnings.warn(f"Could not read {file_path}: {error}", RuntimeWarning)
                continue

            if not file_path.is_file():
                continue

            files.append(
                {
                    "name": file_path.name,
                    "path": str(file_path.resolve()),
                    "extension": file_path.suffix,
                    "size": stats.st_size,
                    "modified_at": datetime.fromtimestamp(stats.st_mtime),
                }
            )

    return files


def scan_directory_recursive(path: str | Path) -> list[dict[str, str | int | datetime]]:
    """Compatibility name for :func:`scan_directory`."""
    return scan_directory(path)


if __name__ == "__main__":
    path = 'C:/Users/ravin/code/projects/findly/'
    data = scan_directory(path)
    for x in data:
        print(x)
