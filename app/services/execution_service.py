import subprocess


def run_project(project_path):

    result = subprocess.run(
        ["python", "main.py"],
        cwd=project_path,
        capture_output=True,
        text=True
    )

    return {
        "stdout": result.stdout,
        "stderr": result.stderr,
        "returncode": result.returncode
    }