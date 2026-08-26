def extract_name(text: str) -> str:
    lines = [line.strip() for line in text.splitlines() if line.strip()]

    if not lines:
        return ""

    # The first meaningful line is usually the candidate's name.
    return lines[0]