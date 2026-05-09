import os


def validate_project(project_path):

    required_files = [
        "main.py",
        "requirements.txt",
        "README.md"
    ]

    missing_files = []

    for file in required_files:

        if not os.path.exists(f"{project_path}/{file}"):
            missing_files.append(file)

    return {
        "tests_passed": len(missing_files) == 0,
        "missing_files": missing_files
    }