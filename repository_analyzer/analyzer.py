
import argparse
from pathlib import Path


def analyze_repository(repo_path):
    path = Path(repo_path).resolve()

    # Validate repository path
    if not path.exists():
        print("Error: Repository path does not exist.")
        return None

    if not path.is_dir():
        print("Error: The given path is not a directory.")
        return None

    print(f"Repository found: {path}")

    # List files and folders
    print("\nFiles and folders:")

    for item in sorted(path.iterdir()):
        if item.is_dir():
            print(f"[DIR]  {item.name}")
        else:
            print(f"[FILE] {item.name}")

    # Locate README
    print("\n--- README ANALYSIS ---")

    readme_path = path / "README.md"

    if not readme_path.exists() or not readme_path.is_file():
        print("README.md not found in this repository.")
        return {
            "project_name": "Not found",
            "description": "Not found",
            "features": []
        }

    content = readme_path.read_text(
        encoding="utf-8",
        errors="replace"
    )

    lines = content.splitlines()

    # Extract project name
    project_name = "Not found"

    for line in lines:
        if line.startswith("# "):
            project_name = line[2:].strip()
            break

    print("\n--- PROJECT INFORMATION ---")
    print(f"Project Name: {project_name}")

    # Extract description
    description = "Not found"

    for i, line in enumerate(lines):
        if line.startswith("# "):
            for next_line in lines[i + 1:]:
                next_line = next_line.strip()

                if next_line and not next_line.startswith("<"):
                    description = next_line
                    break
            break

    print(f"Description: {description}")

    # Extract features
    print("\nMain Features:")

    features = []

    for i, line in enumerate(lines):
        if "in three points" in line.lower():
            for next_line in lines[i + 1:]:
                next_line = next_line.strip()

                if next_line.startswith(("- ", "* ")):
                    features.append(next_line[2:])
                elif next_line and features:
                    break

    if features:
        for feature in features:
            print(f"- {feature}")
    else:
        print("No features found.")

    # Return structured data for integration
    return {
        "project_name": project_name,
        "description": description,
        "features": features
    }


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
