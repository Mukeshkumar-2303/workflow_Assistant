from app.services.execution_service import run_project


def execution_agent(project_path):

    result = run_project(project_path)

    return {
        "execution_logs": result,
        "execution_success": result["returncode"] == 0
    }