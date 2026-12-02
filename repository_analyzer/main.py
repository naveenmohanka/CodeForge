
import sys

from repository_analyzer.analyzer import analyze_repository
from repository_analyzer.dependency_analyzer import analyze_dependencies
from repository_analyzer.structure_analyzer import analyze_structure
from repository_analyzer.language_analyzer import analyze_languages
from repository_analyzer.code_statistics import analyze_code_statistics
from repository_analyzer.todo_analyzer import analyze_todos


def main():
    if len(sys.argv) < 2:
        print("Please provide a repository path.")
        return

    repo_path = sys.argv[1]

    print("\n========== CODEFORGE REPOSITORY ANALYZER ==========")

    print("\n[1] README ANALYSIS")
    analyze_repository(repo_path)

    print("\n[2] DEPENDENCY ANALYSIS")
    analyze_dependencies(repo_path)

    print("\n[3] STRUCTURE ANALYSIS")
    analyze_structure(repo_path)

    print("\n[4] PROGRAMMING LANGUAGE ANALYSIS")
    analyze_languages(repo_path)

    print("\n[5] CODE FILE STATISTICS")
    analyze_code_statistics(repo_path)

    print("\n[6] TODO AND FIXME ANALYSIS")
    analyze_todos(repo_path)


if __name__ == "__main__":
    main()
