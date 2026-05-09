from app.services.validation_service import validate_project


def validator_agent(project_path):

    report = validate_project(project_path)

    return {
        "validation_report": report
    }