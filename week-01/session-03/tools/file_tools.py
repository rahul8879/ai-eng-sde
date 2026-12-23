from pathlib import Path


# ==================================================
# 1. WORKSPACE MANAGEMENT
# ==================================================

# Project root directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent
# Directory where the agent manages generated code
WORKSPACE = PROJECT_ROOT / "workspace"
# Create the workspace if it does not exist
WORKSPACE.mkdir(exist_ok=True)

def safe_path(filename):
    """
    Validate a filename and restrict file operations
    to the agent's workspace.
    """

    if Path(filename).name != filename:
        raise ValueError("Only simple filenames are allowed")

    if not filename.endswith(".py"):
        raise ValueError("Only Python files are allowed")

    path = WORKSPACE / filename

    if path.is_symlink():
        raise ValueError("Symbolic links are not allowed")

    if path.resolve().parent != WORKSPACE.resolve():
        raise ValueError("Access outside workspace denied")

    return path



# result = safe_path('test.js')
# print(result)

# ==================================================
# 2. BASIC FILE MANAGEMENT 
# ==================================================


def list_files():
    """Discover existing Python files."""

    return [
        file.name
        for file in WORKSPACE.glob("*.py")
        if not file.is_symlink()
    ]


def read_file(filename):
    """Read the content of an existing file."""

    path = safe_path(filename)

    return path.read_text(encoding="utf-8")


def write_file(filename, content):
    """Create a new file without overwriting it."""

    path = safe_path(filename)

    # Exclusive creation mode protects existing files
    with path.open("x", encoding="utf-8") as file:
        file.write(content)

    return {"created": filename}


# ==================================================
# 3. CODE INSPECTION 
# ==================================================


def search_code(keyword):
    """
    Search existing Python files for a keyword.

    Returns the filename, line number and matching code.
    """

    results = []

    for filename in list_files():

        content = read_file(filename)

        for line_number, line in enumerate(
            content.splitlines(), start=1
        ):

            if keyword in line:
                results.append({
                    "file": filename,
                    "line": line_number,
                    "content": line.strip()
                })

    return results


# ==================================================
# 4. CODE MODIFICATION 
# ==================================================

def edit_file(filename, old_text, new_text):
    """Replace a specific block of existing code."""

    path = safe_path(filename)

    # Read the current implementation
    content = read_file(filename)

    # Avoid ambiguous or unintended replacements
    if not old_text or content.count(old_text) != 1:
        return {
            "status": "error",
            "message": "Expected exactly one matching block"
        }

    # Replace the incorrect block
    updated_content = content.replace(
        old_text,
        new_text,
        1
    )

    # Save the corrected implementation
    path.write_text(
        updated_content,
        encoding="utf-8"
    )

    return {
        "status": "success",
        "file": filename
    }
