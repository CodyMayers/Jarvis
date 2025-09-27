def read_code(filepath):
    """Read the file at *filepath* and return its contents."""
    with open(filepath, "r", encoding="utf-8") as f:
        return f.read()


def write_code(filepath, content):
    """Write the string *content* to *filepath*."""
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)
