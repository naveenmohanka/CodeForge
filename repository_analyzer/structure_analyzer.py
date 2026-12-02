
from pathlib import Path


def analyze_structure(repo_path):
    repo_path = Path(repo_path).resolve()

    if not repo_path.exists():
        print("Repository path does not exist.")
        return None

    if not repo_path.is_dir():
        print("The given path is not a directory.")
        return None

    print("\n--- Repository Structure Analysis ---")
    print(f"\nRepository: {repo_path}")

    # Display top-level files and folders
    print("\nTop-Level Structure:")

    top_level_items = []

    for item in sorted(repo_path.iterdir()):
        if item.is_dir():
            print(f"[DIR]  {item.name}/")
            top_level_items.append({
                "name": item.name,
                "type": "directory"
            })
        else:
            print(f"[FILE] {item.name}")
            top_level_items.append({
                "name": item.name,
                "type": "file"
            })

    # Count files and folders recursively
    total_files = 0
    total_folders = 0

    ignored_folders = {".git", "__pycache__"}

    for item in repo_path.rglob("*"):
        if any(
            part in ignored_folders
            for part in item.relative_to(repo_path).parts
        ):
            continue

        if item.is_file():
            total_files += 1
        elif item.is_dir():
            total_folders += 1

    print("\nRepository Statistics:")
    print(f"Total files: {total_files}")
    print(f"Total folders: {total_folders}")

    # Identify important folders
    important_folders = [
        "src",
        "tests",
        "docs",
        "examples",
        ".github",
    ]

    print("\nImportant Folders:")

    found_folders = []

    for folder in important_folders:
        folder_path = repo_path / folder

        if folder_path.is_dir():
            print(f"- {folder}/ : Found")
            found_folders.append(folder)
        else:
            print(f"- {folder}/ : Not found")

    # Return structured data
    return {
        "repository_path": str(repo_path),
        "top_level_items": top_level_items,
        "total_files": total_files,
        "total_folders": total_folders,
        "important_directories": found_folders
    }


if __name__ == "__main__":
    import sys

    if len(sys.argv) < 2:
        print(
            "Usage: python -m repository_analyzer.structure_analyzer "
            "<repo_path>"
        )
    else:
        analyze_structure(sys.argv[1])
