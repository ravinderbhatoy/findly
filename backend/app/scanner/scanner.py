from datetime import datetime
import os
from pathlib import Path
import warnings


def scan_directory(path):
    data = []
    if not path:
        return
    p = Path(path)
    if not p.exists():
        print(f"{path} doesn't exist")
        return
    for x in p.iterdir():
        stats = x.stat()
        details = {
            'name': x.name,
            'ext': x.suffix,
            'stem': x.stem,
            'abs_path': x.resolve(),
            'meta': stats,
            'size': stats.st_size,
            'mtime': datetime.fromtimestamp(stats.st_mtime)
        }
        data.append(details)
    return data


def scan_directory_recursive(path):
    """Return metadata for files under a directory, including nested folders.

    Symlinks are skipped so scanning an approved directory cannot wander
    outside it. Entries that cannot be read are reported and skipped.
    """
    root = Path(path).expanduser()  # why expand_user
    if not root.exists():
        raise FileNotFoundError(f"Directory does not exist: {root}")
    if not root.is_dir():
        raise NotADirectoryError(f"Path is not a directory: {root}")

    files = []

    def report_walk_error(error):
        warnings.warn(f"Could not scan directory entry: {error}", RuntimeWarning)

    for current_dir, directory_names, file_names in os.walk(
        root, followlinks=False, onerror=report_walk_error
    ):
        current_path = Path(current_dir)

        # Do not descend through symlinked directories.
        directory_names[:] = [
            name for name in directory_names
            if not (current_path / name).is_symlink()
        ]

        for name in file_names:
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


if __name__ == "__main__":
    path = '/home/raypamber/code/'
    data = scan_directory_recursive(path)
    print(data)
