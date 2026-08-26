from app.services.resume_parser import parse_resume
from app.services.job_parser import parse_job_description
from app.services.matching_engine import calculate_skill_match
from app.services.project_matcher import calculate_project_relevance
from app.services.ai_analyzer import analyze_project_relevance
from app.services.ats_scorer import calculate_ats_score


resume = parse_resume("resume.pdf")


job_text = """
Python Developer

Required Skills:
Python
Django
PostgreSQL

Preferred Skills:
Docker
Git
REST API
"""


job = parse_job_description(job_text)


skill_result = calculate_skill_match(
    resume,
    job
)


project_results = calculate_project_relevance(
    resume,
    job
)


ai_results = []

for project in resume.projects:

    project_name = project.get(
        "name",
        ""
    )

    project_description = " ".join(
        project.get(
            "description",
            []
        )
    )

    analysis = analyze_project_relevance(
        project_name,
        project_description,
        job_text
    )

    ai_results.append(
        analysis
    )


ats_result = calculate_ats_score(
    skill_result["score"],
    ai_results
)


print("\n========== JOB ==========\n")

print("Required Skills:")

for skill in job.required_skills:
    print("-", skill)


print("\nPreferred Skills:")

for skill in job.preferred_skills:
    print("-", skill)


print("\n========== SKILL MATCH ==========\n")

print("Matched Required Skills:")

for skill in skill_result["matched_required"]:
    print("✓", skill)


print("\nMissing Required Skills:")

for skill in skill_result["missing_required"]:
    print("✗", skill)


print("\nMatched Preferred Skills:")

for skill in skill_result["matched_preferred"]:
    print("✓", skill)


print("\nMissing Preferred Skills:")

for skill in skill_result["missing_preferred"]:
    print("✗", skill)


print(
    "\nWeighted Skill Score:",
    skill_result["score"],
    "%"
)


print("\n========== PROJECT RELEVANCE ==========\n")

for project in project_results:

    print(
        "Project:",
        project["name"]
    )

    print(
        "Matched Skills:",
        project["matched_skills"]
    )

    print(
        "Relevance:",
        project["relevance"],
        "%"
    )

    print()


print("\n========== AI PROJECT ANALYSIS ==========\n")

for result in ai_results:

    print(
        "Project:",
        result["project"]
    )

    print(
        "Relevance Score:",
        result["relevance_score"]
    )

    print(
        "Matched Concepts:",
        result["matched_concepts"]
    )

    print(
        "Reasoning:",
        result["reasoning"]
    )

    print()


print("\n========== FINAL ATS SCORE ==========\n")

print(
    "Skill Match:",
    ats_result["skill_score"],
    "%"
)

print(
    "Project Relevance:",
    ats_result["project_score"],
    "%"
)

print(
    "FINAL ATS SCORE:",
    ats_result["final_score"],
    "%"
)