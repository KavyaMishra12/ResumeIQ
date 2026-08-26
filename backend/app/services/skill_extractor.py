SKILL_CATEGORIES = {
    "programming_languages": [
        "programming languages",
        "languages",
    ],
    "frameworks": [
        "frameworks & technologies",
        "frameworks",
        "technologies",
    ],
    "developer_tools": [
        "developer tools",
        "tools",
    ],
}


def normalize(text: str) -> str:
    return text.strip().lower()


def extract_skills(skill_lines: list[str]) -> dict:
    skills = {
        "programming_languages": [],
        "frameworks": [],
        "developer_tools": [],
    }

    current_category = None

    for line in skill_lines:
        cleaned = normalize(line)

      
        cleaned = cleaned.lstrip("•-").strip()

        if cleaned in SKILL_CATEGORIES["programming_languages"]:
            current_category = "programming_languages"
            continue

        if cleaned in SKILL_CATEGORIES["frameworks"]:
            current_category = "frameworks"
            continue

        if cleaned in SKILL_CATEGORIES["developer_tools"]:
            current_category = "developer_tools"
            continue

        if current_category and cleaned:
            skills[current_category].append(line.strip("•- ").strip())

    return skills