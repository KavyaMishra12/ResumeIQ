def generate_suggestions(
    matched_required,
    missing_required,
    matched_preferred,
    missing_preferred,
    project_analysis
):

    suggestions = []

    for skill in missing_required:

        suggestions.append({
            "type": "required_skill",
            "skill": skill,
            "priority": "high",
            "message": (
                f"Add {skill} to your resume if you "
                f"have genuine experience with it."
            )
        })


    for skill in missing_preferred:

        suggestions.append({
            "type": "preferred_skill",
            "skill": skill,
            "priority": "medium",
            "message": (
                f"Consider highlighting {skill} "
                f"if you have relevant experience."
            )
        })


    for project in project_analysis:

        score = project.get(
            "relevance_score",
            0
        )

        if score < 50:

            suggestions.append({
                "type": "project",
                "skill": None,
                "priority": "medium",
                "message": (
                    f"Strengthen the description of "
                    f"{project.get('project', 'this project')} "
                    f"by highlighting technologies and "
                    f"responsibilities relevant to the job."
                )
            })


    if not suggestions:

        suggestions.append({
            "type": "general",
            "skill": None,
            "priority": "low",
            "message": (
                "Your resume is already well aligned "
                "with this job description."
            )
        })


    return suggestions