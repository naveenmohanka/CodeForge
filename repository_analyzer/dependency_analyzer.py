
import tomllib
from pathlib import Path


def analyze_dependencies(repo_path):
    repo_path = Path(repo_path).resolve()
    pyproject_file = repo_path / "pyproject.toml"

    if not pyproject_file.exists():
        print("No pyproject.toml file found.")
        return {
            "project_dependencies": [],
            "python_version": "Not specified",
            "optional_dependencies": {},
            "dependency_groups": {},
            "build_dependencies": []
        }

    with open(pyproject_file, "rb") as file:
        data = tomllib.load(file)

    project = data.get("project", {})
    dependency_groups = data.get("dependency-groups", {})
    optional_dependencies = project.get("optional-dependencies", {})
    build_system = data.get("build-system", {})

    print("\n--- Dependency Analysis ---")

    # Project dependencies
    print("\nProject Dependencies:")
    dependencies = project.get("dependencies", [])

    if dependencies:
        for dependency in dependencies:
            print("-", dependency)
    else:
        print("No project dependencies found.")

    # Python version
    python_version = project.get("requires-python", "Not specified")

    print("\nPython Version Requirement:")
    print(python_version)

    # Optional dependencies
    print("\nOptional Dependencies:")

    if optional_dependencies:
        for group, packages in optional_dependencies.items():
            print(f"\n{group}:")
            for package in packages:
                print("-", package)
    else:
        print("No optional dependencies found.")

    # Dependency groups
    print("\nDependency Groups:")

    if dependency_groups:
        for group, packages in dependency_groups.items():
            print(f"\n{group}:")
            for package in packages:
                print("-", package)
    else:
        print("No dependency groups found.")

    # Build dependencies
    print("\nBuild Dependencies:")
    build_dependencies = build_system.get("requires", [])

    if build_dependencies:
        for dependency in build_dependencies:
            print("-", dependency)
    else:
        print("No build dependencies found.")

    # Return structured data
    return {
        "project_dependencies": dependencies,
        "python_version": python_version,
        "optional_dependencies": optional_dependencies,
        "dependency_groups": dependency_groups,
        "build_dependencies": build_dependencies
    }


if __name__ == "__main__":
    import sys

    if len(sys.argv) < 2:
        print(
            "Usage: python -m repository_analyzer.dependency_analyzer "
            "<repo_path>"
        )
    else:
        analyze_dependencies(sys.argv[1])
