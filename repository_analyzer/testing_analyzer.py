
from pathlib import Path
import tomllib
import re


IGNORED_DIRS = {
    ".git",
    "__pycache__",
    ".venv",
    "venv",
    "node_modules",
    ".tox",
    "build",
    "dist"
}


def analyze_testing(repo_path):
    repo_path = Path(repo_path).resolve()

    frameworks = []
    test_files = []

    # Detect testing frameworks from pyproject.toml
    pyproject_file = repo_path / "pyproject.toml"

    if pyproject_file.exists():
        try:
            with open(pyproject_file, "rb") as file:
                config = tomllib.load(file)

            config_text = str(config).lower()

            if "pytest" in config_text:
                frameworks.append("pytest")

            if "unittest" in config_text:
                frameworks.append("unittest")

        except (OSError, tomllib.TOMLDecodeError):
            pass

    # Detect testing frameworks from requirements files
    for requirements_file in repo_path.glob("requirements*.txt"):
        try:
            content = requirements_file.read_text(
                encoding="utf-8",
                errors="ignore"
            ).lower()

            if re.search(r"(?m)^\s*pytest(?:[<=>~!\[]|$)", content):
                if "pytest" not in frameworks:
                    frameworks.append("pytest")

            if re.search(r"(?m)^\s*unittest(?:[<=>~!\[]|$)", content):
                if "unittest" not in frameworks:
                    frameworks.append("unittest")

        except OSError:
            continue

    # Find test files
    for file_path in repo_path.rglob("*"):
        if not file_path.is_file():
            continue

        relative_path = file_path.relative_to(repo_path)

        if any(part in IGNORED_DIRS for part in relative_path.parts):
            continue

        if (
            file_path.name.startswith("test_")
            or file_path.name.endswith("_test.py")
            or file_path.name == "conftest.py"
        ):
            test_files.append(str(relative_path))

    return {
        "frameworks": frameworks,
        "test_files": sorted(test_files)
    }


if __name__ == "__main__":
    import sys

    if len(sys.argv) < 2:
        print("Please provide a repository path.")
    else:
        result = analyze_testing(sys.argv[1])

        print("\n========== TESTING ANALYSIS ==========")
        print("Frameworks:", result["frameworks"])
        print("Total test files:", len(result["test_files"]))

        for test_file in result["test_files"][:10]:
            print("-", test_file)

        print("\n========== ANALYSIS COMPLETE ==========")
