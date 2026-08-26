from app.services.pdf_parser import extract_text_from_pdf
from app.services.contact_extractor import (
    extract_email,
    extract_phone,
    extract_linkedin,
    extract_github,
)
from app.services.name_extractor import extract_name
from app.services.section_extractor import extract_sections
from app.services.skill_extractor import extract_skills
from app.services.project_extractor import extract_projects
from app.services.education_extractor import extract_education
from app.models.resume_model import Resume


def parse_resume(file_path: str) -> Resume:
    # 1. Extract raw text
    text = extract_text_from_pdf(file_path)

    # 2. Extract personal information
    name = extract_name(text)
    email = extract_email(text)
    phone = extract_phone(text)
    linkedin = extract_linkedin(text)
    github = extract_github(text)

    # 3. Detect sections
    sections = extract_sections(text)

    # 4. Structure skills
    skills = extract_skills(
        sections.get("skills", [])
    )

    # 5. Structure projects
    projects = extract_projects(
        sections.get("projects", [])
    )

    # 6. Structure education
    education = extract_education(
        sections.get("education", [])
    )

    # 7. Create Resume object
    resume = Resume(
        name=name,
        email=email,
        phone=phone,
        linkedin=linkedin,
        github=github,
        skills=skills,
        education=education,
        experience=sections.get("experience", []),
        projects=projects,
        certifications=sections.get("certifications", []),
    )

    return resume