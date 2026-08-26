import re
def extract_email(text: str) -> str:
    pattern = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"
    match = re.search(pattern, text)

    return match.group(0) if match else ""


def extract_phone(text: str) -> str:
    pattern = r"(?:\+?\d{1,3}[-.\s]?)?(?:\(?\d{3}\)?[-.\s]?)?\d{3}[-.\s]?\d{4,}"
    match = re.search(pattern, text)

    return match.group(0) if match else ""


def extract_linkedin(text: str) -> str:
    pattern = r"(?:https?://)?(?:www\.)?linkedin\.com/in/[A-Za-z0-9_-]+"
    match = re.search(pattern, text, re.IGNORECASE)

    return match.group(0) if match else ""


def extract_github(text: str) -> str:
    pattern = r"(?:https?://)?(?:www\.)?github\.com/[A-Za-z0-9_-]+"
    match = re.search(pattern, text, re.IGNORECASE)

    return match.group(0) if match else ""