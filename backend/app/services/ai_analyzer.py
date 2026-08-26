import re


CONCEPTS = {

    "python": [
        "python"
    ],

    "django": [
        "django"
    ],

    "postgresql": [
        "postgresql",
        "postgres"
    ],

    "docker": [
        "docker",
        "container",
        "containerization"
    ],

    "git": [
        "git",
        "github",
        "git-based",
        "version control"
    ],

    "rest api": [
        "rest api",
        "restful api",
        "api integration",
        "api"
    ],

    "backend development": [
        "backend",
        "backend development",
        "backend application",
        "server-side"
    ],

    "database integration": [
        "database",
        "database integration",
        "sql",
        "database management"
    ],

    "web development": [
        "web application",
        "web development",
        "website",
        "web-based"
    ],

    "team collaboration": [
        "team",
        "collaborated",
        "collaboration",
        "6-member team",
        "teamwork"
    ]
}


def analyze_project_relevance(
    project_name: str,
    project_description: str,
    job_text: str
) -> dict:

    project_text = (
        project_name + " " + project_description
    ).lower()

    job_text = job_text.lower()


    matched_concepts = []


    for concept, keywords in CONCEPTS.items():

        project_has_concept = any(
            keyword in project_text
            for keyword in keywords
        )

        job_requires_concept = any(
            keyword in job_text
            for keyword in keywords
        )

        if (
            project_has_concept
            and job_requires_concept
        ):
            matched_concepts.append(
                concept
            )


    job_terms = set(
        re.findall(
            r"\b[a-zA-Z][a-zA-Z0-9+#.-]*\b",
            job_text
        )
    )


    project_terms = set(
        re.findall(
            r"\b[a-zA-Z][a-zA-Z0-9+#.-]*\b",
            project_text
        )
    )


    overlap = (
        job_terms.intersection(
            project_terms
        )
    )


    concept_score = (
        len(matched_concepts) * 15
    )


    keyword_bonus = min(
        len(overlap) * 3,
        25
    )


    score = min(
        concept_score + keyword_bonus,
        100
    )


    if matched_concepts:

        reasoning = (
            "The project contains concepts "
            "that are relevant to the job "
            "description: "
            + ", ".join(
                matched_concepts
            )
            + "."
        )

    else:

        reasoning = (
            "The project has limited direct "
            "overlap with the job description."
        )


    return {

        "project": project_name,

        "relevance_score": score,

        "matched_concepts":
            matched_concepts,

        "reasoning":
            reasoning
    }