import re


def clean_line(line: str) -> str:
    """Remove common bullet characters and extra whitespace."""
    return re.sub(r"^[•\-–—]\s*", "", line.strip())


def extract_projects(project_lines: list[str]) -> list[dict]:
    projects = []

    current_project = None

    for line in project_lines:
        line = clean_line(line)

        if not line:
            continue

        
        if len(line) < 80 and not line.endswith("."):
            if current_project:
                projects.append(current_project)

            current_project = {
                "name": line,
                "description": []
            }

        elif current_project:
            current_project["description"].append(line)

  
    if current_project:
        projects.append(current_project)

    return projects