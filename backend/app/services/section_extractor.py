import re


SECTION_NAMES = {
    "education": [
        "education",
        "academic background",
        "academic qualifications",
    ],

    "skills": [
        "skills",
        "technical skills",
        "technologies",
        "technical expertise",
    ],

    "soft_skills": [
        "soft skills",
        "professional skills",
        "interpersonal skills",
    ],

    "experience": [
        "experience",
        "work experience",
        "professional experience",
        "employment",
    ],

    "projects": [
        "projects",
        "personal projects",
        "academic projects",
    ],

    "certifications": [
        "certifications",
        "certificates",
        "licenses",
    ],
}


def clean_heading(line: str) -> str:
    line = line.strip().lower()
    line = re.sub(r"[^a-zA-Z\s]", "", line)
    return line.strip()


def get_section_name(line: str):
    cleaned_line = clean_heading(line)

    for section, names in SECTION_NAMES.items():
        if cleaned_line in names:
            return section

    return None


def extract_sections(text: str) -> dict:
    sections = {}

    current_section = None

    for line in text.splitlines():
        line = line.strip()

        if not line:
            continue

        section_name = get_section_name(line)

        if section_name:
            current_section = section_name
            sections[current_section] = []
            continue

        if current_section:
            sections[current_section].append(line)

    return sections