
from pathlib import Path
import sys


SUPPORTED_EXTENSIONS = {
    ".py",
    ".c",
    ".cpp",
    ".h",
    ".java",
    ".js",
    ".ts",
    ".dart",
    ".go",
    ".rs",
    ".php",
    ".rb",
    ".sh",
}


def analyze_code_statistics(repo_path):
    repo_path = Path(repo_path).resolve()

    if not repo_path.exists() or not repo_path.is_dir():
        print("Invalid repository path.")
        return None

    total_lines = 0
    code_lines = 0
    blank_lines = 0
    comment_lines = 0
    analyzed_files = 0

    ignored_directories = {
        ".git",
        "__pycache__",
        ".venv",
        "venv",
        "node_modules",
    }

    for file_path in repo_path.rglob("*"):

        # Ignore unwanted directories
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
                lines = file.readlines()

            analyzed_files += 1

            for line in lines:
                total_lines += 1
                stripped_line = line.strip()

                if not stripped_line:
                    blank_lines += 1

                elif stripped_line.startswith("#"):
                    comment_lines += 1

                elif stripped_line.startswith("//"):
                    comment_lines += 1

                elif stripped_line.startswith("/*"):
                    comment_lines += 1

                elif stripped_line.startswith("*"):
                    comment_lines += 1

                else:
                    code_lines += 1

        except (UnicodeDecodeError, OSError):
            continue

    print("\nCode File Statistics")
    print("-------------------")
    print(f"Files analyzed: {analyzed_files}")
    print(f"Total lines: {total_lines}")
    print(f"Code lines: {code_lines}")
    print(f"Blank lines: {blank_lines}")
    print(f"Comment lines: {comment_lines}")

    # Return structured data
    return {
        "files_analyzed": analyzed_files,
        "total_lines": total_lines,
        "code_lines": code_lines,
        "blank_lines": blank_lines,
        "comment_lines": comment_lines
    }


if __name__ == "__main__":
    repo_path = sys.argv[1] if len(sys.argv) > 1 else "../click"
    analyze_code_statistics(repo_path)
