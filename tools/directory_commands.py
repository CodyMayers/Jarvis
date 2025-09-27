import os
import json
from typing import List

# A simple tool that lists the contents of a directory.
# It can be used by the agent to discover files and subfolders.
# The function returns a JSON‑serialisable list of entries.
# It accepts an optional "recursive" flag to walk the tree.

def list_directory(directory: str, recursive: bool = False) -> List[dict]:
    """Return a list of entries in *directory*.

    Parameters
    ----------
    directory:
        Path to the directory to list.
    recursive:
        If ``True`` the function will walk the directory tree and return
        entries for all sub‑directories.

    Returns
    -------
    List[dict]
        Each dict contains:
        * ``name`` – the file or directory name
        * ``path`` – the absolute path
        * ``type`` – ``file`` or ``dir``

    Raises
    ------
    FileNotFoundError
        If *directory* does not exist.
    PermissionError
        If the directory cannot be accessed.
    """
    if not os.path.isdir(directory):
        raise FileNotFoundError(f"{directory} is not a directory or does not exist")

    entries = []

    def _collect(path: str):
        for entry in os.scandir(path):
            entry_type = "dir" if entry.is_dir() else "file"
            entries.append({"name": entry.name, "path": entry.path, "type": entry_type})
            if recursive and entry.is_dir():
                _collect(entry.path)

    _collect(os.path.abspath(directory))
    # Sort for consistency
    entries.sort(key=lambda e: e["path"])
    return entries

# Example usage
if __name__ == "__main__":
    import pprint
    try:
        pprint.pprint(list_directory(".", recursive=True)[:10])
    except Exception as exc:
        print(f"Error: {exc}")
