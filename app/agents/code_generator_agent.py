from app.services.file_service import create_project_structure


def code_generator_agent(plan: dict):

    project_name = plan.get("project_name", "generated_api")

    project_path = create_project_structure(project_name)

    main_file = f"""
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {{"message": "API Running Successfully"}}
"""

    with open(f"{project_path}/main.py", "w") as file:
        file.write(main_file)

    requirements = """
fastapi
uvicorn
"""

    with open(f"{project_path}/requirements.txt", "w") as file:
        file.write(requirements)

    readme = f"""
# {project_name}

Generated using AI Engineering Workflow Assistant
"""

    with open(f"{project_path}/README.md", "w") as file:
        file.write(readme)

    dockerfile = """
FROM python:3.11

WORKDIR /app

COPY . .

RUN pip install -r requirements.txt

CMD ["python", "main.py"]
"""

    with open(f"{project_path}/Dockerfile", "w") as file:
        file.write(dockerfile)

    return {
        "project_path": project_path,
        "generated_files": [
            "main.py",
            "requirements.txt",
            "README.md",
            "Dockerfile"
        ]
    }