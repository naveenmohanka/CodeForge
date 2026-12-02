
from pathlib import Path
import sys
import re


SUPPORTED_EXTENSIONS = {
    ".py", ".c", ".cpp", ".h", ".java",
    ".js", ".ts", ".dart", ".go", ".rs",
    ".php", ".rb", ".sh",
}

# Detect TODO or FIXME inside comments
MARKER_PATTERN = re.compile(
    r"(?:#|//|/\*|\*)\s*(TODO|FIXME)\b",
    re.IGNORECASE
)


def analyze_todos(repo_path):
    repo_path = Path(repo_path)

    if not repo_path.exists() or not repo_path.is_dir():
        print("Invalid repository path.")
        return

    todo_items = []
    fixme_items = []

    ignored_directories = {
        ".git",
        "__pycache__",
        ".venv",
        "venv",
        "node_modules",
    }

    for file_path in repo_path.rglob("*"):

        # Skip unwanted directories
        if any(part in ignored_directories for part in file_path.parts):
            continue

        if not file_path.is_file():
            continue

        if file_path.suffix.lower() not in SUPPORTED_EXTENSIONS:
            continue

        try:
            with open(file_path, "r", encoding="utf-8") as file:

                for line_number, line in enumerate(file, start=1):

                    match = MARKER_PATTERN.search(line)

                    if not match:
                        continue

                    marker = match.group(1).upper()

                    item = (
                        file_path,
                        line_number,
                        line.strip()
                    )

                    if marker == "TODO":
                        todo_items.append(item)

                    elif marker == "FIXME":
                        fixme_items.append(item)

        except (UnicodeDecodeError, OSError):
            continue

    # Display results
    print("\nTODO and FIXME Analysis")
    print("----------------------")

    print(f"TODO items found: {len(todo_items)}")
    print(f"FIXME items found: {len(fixme_items)}")

    if todo_items:
        print("\nTODO Items:")

        for file_path, line_number, content in todo_items:
            relative_path = file_path.relative_to(repo_path)
            print(f"{relative_path}:{line_number} - {content}")

    if fixme_items:
        print("\nFIXME Items:")

        for file_path, line_number, content in fixme_items:
            relative_path = file_path.relative_to(repo_path)
            print(f"{relative_path}:{line_number} - {content}")


if __name__ == "__main__":
    repo_path = sys.argv[1] if len(sys.argv) > 1 else "../click"
    analyze_todos(repo_path)
