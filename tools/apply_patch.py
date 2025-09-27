# tools/apply_patch.py
"""
apply_patch – A helper that applies a unified diff to a file.

The tool accepts the following JSON payload:

{
    "filepath": "src/models/user.py",
    "diff": "--- a/src/models/user.py\n+++ b/src/models/user.py\n@@ -23,6 +23,7 @@ class User:\n     def __init__(self, name):\n         self.name = name\n+        self.active = True"
}

It returns:

{
    "success": true,
    "message": "Patch applied successfully.",
    "new_content": "import os\n\ndef bar():\n    pass\n"
}
"""

from __future__ import annotations

import os
from pathlib import Path
from typing import Dict, Any

# ------------- 1️⃣  Helper: apply the diff  -------------------

def _apply_unified_diff(original: str, diff_text: str) -> str:
    """
    Apply a unified diff to the *original* string and return the patched string.
    Raises a ValueError if the diff cannot be applied cleanly.
    """
    from difflib import restore

    diff_lines = diff_text.splitlines(keepends=True)
    try:
        patched = restore(diff_lines, 1)  # 1 = output the "new" file
        return "".join(patched)
    except Exception as exc:
        raise ValueError(f"Failed to apply diff: {exc}") from exc

# ------------- 2️⃣  Main tool function  -------------------

def apply_patch(arguments: Dict[str, Any]) -> Dict[str, Any]:
    """
    Apply a unified diff to the target file.

    Parameters
    ----------
    arguments : dict
        Must contain:
        * `filepath` (str) – Path to the file to patch.
        * `diff` (str)     – The unified diff string.

    Returns
    -------
    dict
        JSON‑serialisable result:
        * `success` (bool)
        * `message` (str)
        * `new_content` (str, optional) – If success, the patched file content.
    """
    print('apply_patch called')
    filepath = arguments.get("filepath")
    diff_text = arguments.get("diff")

    if not filepath or not diff_text:
        raise ValueError("Both 'filepath' and 'diff' arguments are required.")

    target = Path(filepath).expanduser().resolve()
    if not target.is_file():
        raise FileNotFoundError(f"File does not exist: {target}")

    try:
        original = target.read_text(encoding="utf-8")
    except Exception as exc:
        raise IOError(f"Could not read {target}: {exc}") from exc

    try:
        patched = _apply_unified_diff(original, diff_text)
    except ValueError as exc:
        return {"success": False, "message": str(exc)}

    if patched != original:
        try:
            target.write_text(patched, encoding="utf-8")
        except Exception as exc:
            return {"success": False, "message": f"Failed to write file: {exc}"}

    return {
        "success": True,
        "message": "Patch applied successfully.",
        "new_content": patched,
    }

# ------------- 3️⃣  Stand‑alone test harness ------------------
if __name__ == "__main__":
    import json, sys
    import tempfile
    import os

    # Demo: apply a tiny patch to a temporary file
    temp = tempfile.NamedTemporaryFile(delete=False, mode="w+", suffix=".py")
    temp.write("def foo():\n    pass\n")
    temp.flush()

    diff = """--- a/tmp_test.py
+++ b/tmp_test.py
@@ -1,2 +1,3 @@
 def foo():
     pass
+    print('added')"""

    try:
        result = apply_patch({"filepath": temp.name, "diff": diff})
        print(json.dumps(result, indent=2))
    finally:
        temp.close()
        os.unlink(temp.name)
