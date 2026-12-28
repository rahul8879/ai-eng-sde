from pathlib import Path
WORKSPACE = Path(__file__).resolve().parent.parent / "workspace"
WORKSPACE.mkdir(exist_ok=True)
ALLOWED = {".py", ".html", ".css", ".js", ".json", ".txt", ".md"}


def safe_path(name, folder=False):
    parts = name.split("/")
    if (not all(parts) or "\\" in name or WORKSPACE.is_symlink()
            or any(p.startswith(".") or not p.replace("_", "").replace("-", "")
                   .replace(".", "").isalnum() for p in parts)):
        raise ValueError("Invalid workspace path")
    path = WORKSPACE
    for part in parts:
        path = path / part
        if path.is_symlink():
            raise ValueError("Symlinks are forbidden")
    if not folder and path.suffix not in ALLOWED:
        raise ValueError("Unsupported file type")
    return path




def list_files():
    files = []
    for p in WORKSPACE.rglob("*"):
        if p.is_file():
            name = p.relative_to(WORKSPACE).as_posix()
            try:
                safe_path(name)
                files.append(name)
            except ValueError:
                pass
    return sorted(files)


def read_file(filename):
    path = safe_path(filename)
    if path.stat().st_size > 40000:
        raise ValueError("File too large")
    return path.read_text(encoding="utf-8")


def write_file(filename, content):
    if len(content.encode("utf-8")) > 40000 or len(list_files()) >= 100:
        raise ValueError("Workspace size limit")
    with safe_path(filename).open("x", encoding="utf-8") as f:
        f.write(content) 
    return {"created": filename}


def search_code(keyword):
    return [{"file": f, "line": i, "text": line[:300]}
            for f in list_files() for i, line in enumerate(read_file(f).splitlines(), 1)
            if keyword and keyword in line][:50]


def edit_file(filename, old_text, new_text):
    content = read_file(filename)
    if not old_text or content.count(old_text) != 1:
        raise ValueError("Expected one exact matching code block")
    updated = content.replace(old_text, new_text, 1)
    if len(updated.encode("utf-8")) > 40000:
        raise ValueError("File too large")
    safe_path(filename).write_text(updated, encoding="utf-8")
    return {"edited": filename}



def create_directory(directory):
    safe_path(directory, folder=True).mkdir(parents=True, exist_ok=True)
    return {"directory": directory}
