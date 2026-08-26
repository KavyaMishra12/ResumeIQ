import re

SKILL_KEYWORDS = [
    "python",
    "java",
    "javascript",
    "typescript",
    "c++",
    "c#",
    "django",
    "flask",
    "fastapi",
    "react",
    "node.js",
    "spring boot",
    "sql",
    "mysql",
    "postgresql",
    "mongodb",
    "docker",
    "kubernetes",
    "aws",
    "azure",
    "git",
    "github",
    "rest api",
    "machine learning",
    "deep learning",
    "tensorflow",
    "pytorch",
]


def extract_skills_from_text(text: str) -> list[str]:
    text_lower = text.lower()

    found_skills = []

    for skill in SKILL_KEYWORDS:
        if re.search(r"\b" + re.escape(skill) + r"\b", text_lower):
            found_skills.append(skill)

    return found_skills


def extract_job_title(text: str) -> str:
    lines = [
        line.strip()
        for line in text.splitlines()
        if line.strip()
    ]

    if not lines:
        return ""

    return lines[0]


def parse_job_description(text: str):
    from app.models.job_model import JobDescription

    lines = text.splitlines()

    required_text = ""
    preferred_text = ""

    current_section = None

    for line in lines:
        cleaned = line.strip().lower()

        if not cleaned:
            continue

        if "required" in cleaned:
            current_section = "required"
            continue

        if "preferred" in cleaned or "nice to have" in cleaned:
            current_section = "preferred"
            continue

        if current_section == "required":
            required_text += " " + line

        elif current_section == "preferred":
            preferred_text += " " + line

    required_skills = extract_skills_from_text(required_text)
    preferred_skills = extract_skills_from_text(preferred_text)


    if not required_skills and not preferred_skills:
        required_skills = extract_skills_from_text(text)

    return JobDescription(
        title=extract_job_title(text),
        required_skills=required_skills,
        preferred_skills=preferred_skills,
    )