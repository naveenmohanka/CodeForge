
from pathlib import Path


def analyze_structure(repo_path):
    repo_path = Path(repo_path)

    if not repo_path.exists():
        print("Repository path does not exist.")
        return

    if not repo_path.is_dir():
        print("The given path is not a directory.")
        return

    print("\n--- Repository Structure Analysis ---")
    print(f"\nRepository: {repo_path.resolve()}")

    # Display top-level folders and files
    print("\nTop-Level Structure:")

    for item in sorted(repo_path.iterdir()):
        if item.is_dir():
            print(f"[DIR]  {item.name}/")
        else:
            print(f"[FILE] {item.name}")

    # Identify important folders
    important_folders = [
        "src",
        "tests",
        "docs",
        "examples",
        ".github",
    ]

    print("\nImportant Folders:")

    for folder in important_folders:
        folder_path = repo_path / folder

        if folder_path.is_dir():
            print(f"- {folder}/ : Found")
        else:
            print(f"- {folder}/ : Not found")


if __name__ == "__main__":
    import sys

    if len(sys.argv) < 2:
        print(
            "Usage: python -m repository_analyzer.structure_analyzer "
            "<repo_path>"
        )
    else:
        analyze_structure(sys.argv[1])
