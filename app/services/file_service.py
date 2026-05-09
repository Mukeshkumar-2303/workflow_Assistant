import os


def create_project_structure(project_name):

    folders = [
        "routes",
        "services",
        "models",
        "database",
        "tests"
    ]

    base_path = f"app/generated_projects/{project_name}"

    os.makedirs(base_path, exist_ok=True)

    for folder in folders:
        os.makedirs(f"{base_path}/{folder}", exist_ok=True)

    return base_path