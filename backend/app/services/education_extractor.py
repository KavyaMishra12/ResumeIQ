import re


DEGREE_PATTERN = re.compile(
    r"\b(B\.?Tech|B\.?E|B\.?Sc|M\.?Tech|M\.?E|M\.?Sc|MBA|BCA|MCA|Bachelor|Master)\b",
    re.IGNORECASE,
)

YEAR_RANGE_PATTERN = re.compile(
    r"\b\d{4}\s*[-–]\s*\d{4}\b"
)

GPA_PATTERN = re.compile(
    r"\b(CGPA|GPA|SGPA|percentage)\b",
    re.IGNORECASE,
)


def clean_line(line: str) -> str:
    return line.strip().lstrip("•-–— ").strip()


def extract_education(education_lines: list[str]) -> list[dict]:
    education = []

    current = None
    waiting_for_degree = False

    for raw_line in education_lines:
        line = clean_line(raw_line)

        if not line:
            continue

        # A degree line belongs to the institution immediately before it.
        if DEGREE_PATTERN.search(line):
            if current is None:
                current = {
                    "institution": "",
                    "degree": "",
                    "field": "",
                    "duration": "",
                    "gpa": "",
                }

            current["degree"] = line
            waiting_for_degree = False
            continue

        # Duration
        if YEAR_RANGE_PATTERN.search(line):
            if current:
                current["duration"] = line
            continue

        # GPA / CGPA
        if GPA_PATTERN.search(line):
            if current:
                current["gpa"] = line
            continue

        # Curriculum
        if "curriculum" in line.lower():
            if current:
                current["field"] = line
            continue

        # First line is the institution.
        if current is None:
            current = {
                "institution": line,
                "degree": "",
                "field": "",
                "duration": "",
                "gpa": "",
            }
            continue

        if (
            current["institution"]
            and current["degree"]
            and current["duration"]
        ):
            education.append(current)

            current = {
                "institution": line,
                "degree": "",
                "field": "",
                "duration": "",
                "gpa": "",
            }
            continue

       
        if not current["institution"]:
            current["institution"] = line

    if current:
        education.append(current)

    return education