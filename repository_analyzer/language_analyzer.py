
from pathlib import Path
from collections import Counter
import sys


LANGUAGE_EXTENSIONS = {
    ".py": "Python",
    ".c": "C",
    ".cpp": "C++",
    ".h": "C/C++",
    ".java": "Java",
    ".js": "JavaScript",
    ".ts": "TypeScript",
    ".html": "HTML",
    ".css": "CSS",
    ".dart": "Dart",
    ".go": "Go",
    ".rs": "Rust",
    ".php": "PHP",
    ".rb": "Ruby",
    ".sh": "Shell",
}


def analyze_languages(repo_path):
    repo_path = Path(repo_path).resolve()

    if not repo_path.exists() or not repo_path.is_dir():
        print("Invalid repository path.")
        return None

    language_counts = Counter()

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

        if file_path.is_file():
            extension = file_path.suffix.lower()

            if extension in LANGUAGE_EXTENSIONS:
                language = LANGUAGE_EXTENSIONS[extension]
                language_counts[language] += 1

    print("\nProgramming Language Analysis")
    print("---------------------------")

    if not language_counts:
        print("No recognized programming languages found.")
    else:
        for language, count in language_counts.most_common():
            print(f"{language}: {count} files")

    # Return structured data
    return dict(language_counts.most_common())


if __name__ == "__main__":
    repo_path = sys.argv[1] if len(sys.argv) > 1 else "../click"
    analyze_languages(repo_path)
