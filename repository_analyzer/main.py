
import sys
import json
from pathlib import Path

from repository_analyzer.analyzer import analyze_repository
from repository_analyzer.dependency_analyzer import analyze_dependencies
from repository_analyzer.structure_analyzer import analyze_structure
from repository_analyzer.language_analyzer import analyze_languages
from repository_analyzer.code_statistics import analyze_code_statistics
from repository_analyzer.todo_analyzer import analyze_todos
from repository_analyzer.code_analyzer import analyze_code
from repository_analyzer.testing_analyzer import analyze_testing


def main():
    if len(sys.argv) < 2:
        print("Please provide a repository path.")
        return

    repo_path = Path(sys.argv[1]).resolve()

    if not repo_path.exists() or not repo_path.is_dir():
        print("Error: Invalid repository path.")
        return

    print("\n========== CODEFORGE REPOSITORY ANALYZER ==========")

    print("\n[1] README ANALYSIS")
    readme_data = analyze_repository(repo_path)

    print("\n[2] DEPENDENCY ANALYSIS")
    dependency_data = analyze_dependencies(repo_path)

    print("\n[3] STRUCTURE ANALYSIS")
    structure_data = analyze_structure(repo_path)

    print("\n[4] PROGRAMMING LANGUAGE ANALYSIS")
    language_data = analyze_languages(repo_path)

    print("\n[5] CODE FILE STATISTICS")
    statistics_data = analyze_code_statistics(repo_path)

    print("\n[6] TODO AND FIXME ANALYSIS")
    todo_data = analyze_todos(repo_path)

    print("\n[7] CODE ANALYSIS")
    code_data = analyze_code(repo_path)

    print("\n[8] TESTING ANALYSIS")
    testing_data = analyze_testing(repo_path)

    # Extract existing features from README
    existing_features = [
        feature.strip()
        for feature in readme_data.get("features", [])
    ] if readme_data else []

    # Combine all analyzer results
    repository_profile = {
        "schema_version": "1.0",
        "repository": {
            "name": repo_path.name,
            "path": str(repo_path)
        },
        "readme": readme_data,
        "dependencies": dependency_data,
        "structure": structure_data,
        "languages": language_data,
        "code_statistics": statistics_data,
        "todo_analysis": todo_data,
        "existing_features": existing_features,
        "important_files": code_data["important_files"],
        "code_entities": code_data["code_entities"],
        "testing_information": testing_data
    }

    # Create output directory
    output_dir = Path(__file__).resolve().parent.parent / "output"
    output_dir.mkdir(parents=True, exist_ok=True)

    # Save JSON profile
    output_file = output_dir / "repository_profile.json"

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(
            repository_profile,
            file,
            indent=4,
            ensure_ascii=False
        )

    print("\n========== PROFILE GENERATED ==========")
    print(f"Repository profile saved at: {output_file}")


if __name__ == "__main__":
    main()
