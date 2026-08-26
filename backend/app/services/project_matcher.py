from app.services.skill_normalizer import normalize_skills


def calculate_project_relevance(resume, job):
    """
    Compare resume projects against skills required
    by the job description.
    """

    job_skills = set(
        job.required_skills + job.preferred_skills
    )

    job_skills = normalize_skills(job_skills)

    project_results = []

    for project in resume.projects:
        project_name = project.get("name", "")

        description = " ".join(
            project.get("description", [])
        )

        project_text = (
            project_name + " " + description
        ).lower()

        matched_skills = []

        for skill in job_skills:
            if skill in project_text:
                matched_skills.append(skill)

        if job_skills:
            relevance = (
                len(matched_skills) / len(job_skills)
            ) * 100
        else:
            relevance = 0

        project_results.append({
            "name": project_name,
            "matched_skills": sorted(matched_skills),
            "relevance": round(relevance, 2),
        })

    return project_results