def planner_agent(user_requirement: str):

    return {
        "project_name": "generated_api",
        "framework": "FastAPI",
        "database": "SQLite",
        "authentication": "JWT",
        "modules": [
            "tasks"
        ],
        "routes": [
            "/tasks"
        ]
    }