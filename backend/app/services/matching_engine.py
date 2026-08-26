from app.services.skill_normalizer import normalize_skills


def flatten_resume_skills(skills: dict) -> set[str]:
    all_skills = set()

    for category_skills in skills.values():
        for skill in category_skills:
            all_skills.add(skill.strip().lower())

    return normalize_skills(all_skills)


def calculate_skill_match(resume, job):
    resume_skills = flatten_resume_skills(resume.skills)

    required_skills = normalize_skills(
        set(job.required_skills)
    )

    preferred_skills = normalize_skills(
        set(job.preferred_skills)
    )

    matched_required = resume_skills.intersection(required_skills)
    missing_required = required_skills - resume_skills

    matched_preferred = resume_skills.intersection(preferred_skills)
    missing_preferred = preferred_skills - resume_skills

    
    total_points = (
        len(required_skills) * 2
        + len(preferred_skills)
    )

    earned_points = (
        len(matched_required) * 2
        + len(matched_preferred)
    )

    if total_points:
        score = (earned_points / total_points) * 100
    else:
        score = 0

    return {
        "matched_required": sorted(matched_required),
        "missing_required": sorted(missing_required),
        "matched_preferred": sorted(matched_preferred),
        "missing_preferred": sorted(missing_preferred),
        "score": round(score, 2),
    }