from fastapi import APIRouter, File, Form, UploadFile
import shutil
import os

from app.services.resume_parser import parse_resume
from app.services.job_parser import parse_job_description
from app.services.matching_engine import calculate_skill_match
from app.services.ai_analyzer import analyze_project_relevance
from app.services.ats_scorer import calculate_ats_score
from app.services.suggestion_engine import generate_suggestions


router = APIRouter()


@router.post("/analyze")
async def analyze_resume(
    resume: UploadFile = File(...),
    job_description: str = Form(...)
):

    os.makedirs("uploads", exist_ok=True)

    file_path = os.path.join(
        "uploads",
        resume.filename
    )

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(
            resume.file,
            buffer
        )

    resume_data = parse_resume(
        file_path
    )

    job_data = parse_job_description(
        job_description
    )

    skill_result = calculate_skill_match(
        resume_data,
        job_data
    )

    ai_results = []

    for project in resume_data.projects:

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
            job_description
        )

        ai_results.append(
            analysis
        )

    ats_result = calculate_ats_score(
        skill_result["score"],
        ai_results
    )

    suggestions = generate_suggestions(
        skill_result["matched_required"],
        skill_result["missing_required"],
        skill_result["matched_preferred"],
        skill_result["missing_preferred"],
        ai_results
    )

    return {
        "ats_score": ats_result["final_score"],
        "skill_match": ats_result["skill_score"],
        "project_relevance": ats_result["project_score"],
        "matched_required_skills": skill_result[
            "matched_required"
        ],
        "missing_required_skills": skill_result[
            "missing_required"
        ],
        "matched_preferred_skills": skill_result[
            "matched_preferred"
        ],
        "missing_preferred_skills": skill_result[
            "missing_preferred"
        ],
        "project_analysis": ai_results,
        "suggestions": suggestions
    }