import re


SKILL_ALIASES = {
    "github": "git",
    "gitlab": "git",
    "bitbucket": "git",

    "postgres": "postgresql",

    "drf": "rest api",
    "django rest framework": "rest api",
    "django rest framework (drf)": "rest api",

    "js": "javascript",
    "ts": "typescript",

    "reactjs": "react",
    "react.js": "react",

    "node": "node.js",
    "nodejs": "node.js",
}


def clean_skill_text(skill: str) -> str:
    """
    Remove extra descriptive text from a skill.
    Example:
    'GitHub (basic workflow understanding)' -> 'github'
    """

    skill = skill.strip().lower()

    # Remove anything inside parentheses.
    skill = re.sub(r"\([^)]*\)", "", skill)

    # Remove common descriptive phrases.
    descriptive_phrases = [
        "basic workflow understanding",
        "basic knowledge",
        "beginner level",
        "intermediate level",
        "advanced level",
        "proficient in",
        "experience with",
        "experience in",
    ]

    for phrase in descriptive_phrases:
        skill = skill.replace(phrase, "")

    return skill.strip(" -,:;")


def normalize_skill(skill: str) -> str:
    skill = clean_skill_text(skill)

    return SKILL_ALIASES.get(skill, skill)


def normalize_skills(skills: set[str]) -> set[str]:
    return {
        normalize_skill(skill)
        for skill in skills
    }