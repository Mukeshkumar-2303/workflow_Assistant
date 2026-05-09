def debugging_agent(error_logs):

    fixes = []

    stderr = error_logs.get("stderr", "")

    if "ModuleNotFoundError" in stderr:
        fixes.append("Missing dependency detected")

    if "SyntaxError" in stderr:
        fixes.append("Syntax issue detected")

    if "ImportError" in stderr:
        fixes.append("Import issue detected")

    return {
        "debug_logs": fixes
    }