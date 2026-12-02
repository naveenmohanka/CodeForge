
from pathlib import Path
from collections import Counter
import sys


# File extensions mapped to programming languages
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
    repo_path = Path(repo_path)

    # Check whether the repository exists
    if not repo_path.exists() or not repo_path.is_dir():
        print("Invalid repository path.")
        return

    language_counts = Counter()

    # Directories that should be ignored
    ignored_directories = {
        ".git",
        "__pycache__",
        ".venv",
        "venv",
        "node_modules",
    }

    # Scan files inside the repository
    for file_path in repo_path.rglob("*"):

        # Ignore files inside unwanted directories
        if any(part in ignored_directories for part in file_path.parts):
            continue

        if file_path.is_file():
            extension = file_path.suffix.lower()

            # Count files based on their extension
            if extension in LANGUAGE_EXTENSIONS:
                language = LANGUAGE_EXTENSIONS[extension]
                language_counts[language] += 1

    # Display the results
    print("\nProgramming Language Analysis")
    print("---------------------------")

    if not language_counts:
        print("No recognized programming languages found.")
        return

    for language, count in language_counts.most_common():
        print(f"{language}: {count} files")


# Run the analyzer when this file is executed directly
if __name__ == "__main__":
    repo_path = sys.argv[1] if len(sys.argv) > 1 else "../click"
    analyze_languages(repo_path)

