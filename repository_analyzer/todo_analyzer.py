
from pathlib import Path
import sys
import re


SUPPORTED_EXTENSIONS = {
    ".py", ".c", ".cpp", ".h", ".java",
    ".js", ".ts", ".dart", ".go", ".rs",
    ".php", ".rb", ".sh",
}

MARKER_PATTERN = re.compile(
    r"(?:#|//|/\*|\*)\s*(TODO|FIXME)\b",
    re.IGNORECASE
)


def analyze_todos(repo_path):
    repo_path = Path(repo_path).resolve()

    if not repo_path.exists() or not repo_path.is_dir():
        print("Invalid repository path.")
        return None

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

        if any(
            part in ignored_directories
            for part in file_path.relative_to(repo_path).parts
        ):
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

                    item = {
                        "file": str(file_path.relative_to(repo_path)),
                        "line": line_number,
                        "content": line.strip()
                    }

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
        for item in todo_items:
            print(
                f"{item['file']}:{item['line']} - "
                f"{item['content']}"
            )

    if fixme_items:
        print("\nFIXME Items:")
        for item in fixme_items:
            print(
                f"{item['file']}:{item['line']} - "
                f"{item['content']}"
            )

    # Return structured data
    return {
        "todo_count": len(todo_items),
        "fixme_count": len(fixme_items),
        "todo_items": todo_items,
        "fixme_items": fixme_items
    }


if __name__ == "__main__":
    repo_path = sys.argv[1] if len(sys.argv) > 1 else "../click"
    analyze_todos(repo_path)
