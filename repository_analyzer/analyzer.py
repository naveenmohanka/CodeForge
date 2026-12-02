
import argparse
from pathlib import Path


def analyze_repository(repo_path):
    path = Path(repo_path).resolve()

    # Check whether the repository path exists
    if not path.exists():
        print("Error: Repository path does not exist.")
        return

    # Check whether the path is a folder
    if not path.is_dir():
        print("Error: The given path is not a directory.")
        return

    print(f"Repository found: {path}")

    # List files and folders
    print("\nFiles and folders:")

    for item in sorted(path.iterdir()):
        if item.is_dir():
            print(f"[DIR]  {item.name}")
        else:
            print(f"[FILE] {item.name}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Analyze an open-source repository"
    )

    parser.add_argument(
        "repo_path",
        help="Path to the repository"
    )

    args = parser.parse_args()

    analyze_repository(args.repo_path)

