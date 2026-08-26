def calculate_ats_score(
    skill_score,
    ai_results
):
    if ai_results:
        project_score = sum(
            result["relevance_score"]
            for result in ai_results
        ) / len(ai_results)
    else:
        project_score = 0

    final_score = (
        skill_score * 0.70
        + project_score * 0.30
    )

    return {
        "skill_score": round(
            skill_score,
            2
        ),
        "project_score": round(
            project_score,
            2
        ),
        "final_score": round(
            final_score,
            2
        )
    }