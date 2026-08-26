const resumeInput =
    document.getElementById("resume");

const fileName =
    document.getElementById("file-name");

const jobDescription =
    document.getElementById("job-description");

const analyzeButton =
    document.getElementById("analyze-btn");

const loading =
    document.getElementById("loading");

const results =
    document.getElementById("results");

const atsScore =
    document.getElementById("ats-score");

const skillScore =
    document.getElementById("skill-score");

const projectScore =
    document.getElementById("project-score");

const matchedSkills =
    document.getElementById("matched-skills");

const missingSkills =
    document.getElementById("missing-skills");

const projectResults =
    document.getElementById("project-results");

const suggestionsResults =
    document.getElementById("suggestions-results");

const scoreMessage =
    document.getElementById("score-message");


resumeInput.addEventListener(
    "change",
    () => {

        if (resumeInput.files.length > 0) {
            fileName.textContent =
                resumeInput.files[0].name;
        }

    }
);


analyzeButton.addEventListener(
    "click",
    async () => {

        const resume =
            resumeInput.files[0];

        const jobText =
            jobDescription.value.trim();


        if (!resume) {
            alert(
                "Please upload your resume."
            );
            return;
        }


        if (!jobText) {
            alert(
                "Please paste the job description."
            );
            return;
        }


        const formData =
            new FormData();


        formData.append(
            "resume",
            resume
        );


        formData.append(
            "job_description",
            jobText
        );


        loading.classList.remove(
            "hidden"
        );

        results.classList.add(
            "hidden"
        );

        analyzeButton.disabled =
            true;


        try {

            const response =
                await fetch(
                    "http://127.0.0.1:8000/api/analyze",
                    {
                        method: "POST",
                        body: formData
                    }
                );


            if (!response.ok) {

                const errorText =
                    await response.text();

                console.error(
                    "Backend error:",
                    errorText
                );

                throw new Error(
                    "Analysis request failed."
                );
            }


            const data =
                await response.json();


            console.log(
                "ResumeIQ analysis:",
                data
            );


            displayResults(data);

        } catch (error) {

            console.error(
                "ResumeIQ error:",
                error
            );

            alert(
                "Something went wrong while analyzing the resume."
            );

        } finally {

            loading.classList.add(
                "hidden"
            );

            analyzeButton.disabled =
                false;

        }

    }
);


function displayResults(data) {

    results.classList.remove(
        "hidden"
    );


    const score =
        Number(data.ats_score) || 0;


    atsScore.textContent =
        Math.round(score);


    skillScore.textContent =
        `${data.skill_match}%`;


    projectScore.textContent =
        `${data.project_relevance}%`;


    updateScoreRing(score);


    updateScoreMessage(
        score
    );


    const allMatchedSkills = [
        ...(data.matched_required_skills || []),
        ...(data.matched_preferred_skills || [])
    ];


    const allMissingSkills = [
        ...(data.missing_required_skills || []),
        ...(data.missing_preferred_skills || [])
    ];


    renderSkills(
        matchedSkills,
        allMatchedSkills
    );


    renderSkills(
        missingSkills,
        allMissingSkills
    );


    renderProjects(
        data.project_analysis
    );


    renderSuggestions(
        data.suggestions
    );


    results.scrollIntoView({
        behavior: "smooth"
    });

}


function updateScoreRing(score) {

    const scoreRing =
        document.querySelector(".score-ring");

    if (!scoreRing) {
        return;
    }


    const percentage =
        Math.max(
            0,
            Math.min(
                100,
                Number(score) || 0
            )
        );


    const degrees =
        percentage * 3.6;


    scoreRing.style.background = `
        conic-gradient(
            var(--purple) 0deg,
            var(--purple) ${degrees}deg,
            #ececf3 ${degrees}deg,
            #ececf3 360deg
        )
    `;
}


function renderSkills(
    container,
    skills
) {

    container.innerHTML = "";


    if (
        !skills ||
        skills.length === 0
    ) {

        const empty =
            document.createElement(
                "span"
            );

        empty.textContent =
            "None";

        empty.className =
            "skill";

        container.appendChild(
            empty
        );

        return;
    }


    const uniqueSkills = [
        ...new Set(
            skills.map(
                skill =>
                    skill.toLowerCase()
            )
        )
    ];


    uniqueSkills.forEach(
        skill => {

            const element =
                document.createElement(
                    "span"
                );

            element.className =
                "skill";

            element.textContent =
                skill;

            container.appendChild(
                element
            );

        }
    );

}


function renderProjects(
    projects
) {

    projectResults.innerHTML =
        "";


    if (
        !projects ||
        projects.length === 0
    ) {

        projectResults.innerHTML =
            "<p>No project analysis available.</p>";

        return;
    }


    projects.forEach(
        project => {

            const card =
                document.createElement(
                    "div"
                );

            card.className =
                "project-result";


            const title =
                document.createElement(
                    "h3"
                );

            title.textContent =
                project.project ||
                "Project";


            const score =
                document.createElement(
                    "div"
                );

            score.className =
                "project-score";

            score.textContent =
                `Relevance: ${project.relevance_score}%`;


            const concepts =
                document.createElement(
                    "p"
                );


            const matchedConcepts =
                project.matched_concepts ||
                [];


            concepts.textContent =
                `Matched concepts: ${
                    matchedConcepts.length > 0
                        ? matchedConcepts.join(", ")
                        : "None"
                }`;


            const reasoning =
                document.createElement(
                    "p"
                );


            reasoning.textContent =
                project.reasoning ||
                "No reasoning available.";


            card.appendChild(
                title
            );

            card.appendChild(
                score
            );

            card.appendChild(
                concepts
            );

            card.appendChild(
                reasoning
            );


            projectResults.appendChild(
                card
            );

        }
    );

}


function renderSuggestions(
    suggestions
) {

    suggestionsResults.innerHTML =
        "";


    if (
        !suggestions ||
        suggestions.length === 0
    ) {

        suggestionsResults.innerHTML =
            "<p>No improvement suggestions available.</p>";

        return;
    }


    suggestions.forEach(
        (suggestion, index) => {

            const card =
                document.createElement(
                    "div"
                );


            card.className =
                "suggestion-card";


            const number =
                document.createElement(
                    "div"
                );


            number.className =
                "suggestion-number";


            number.textContent =
                String(index + 1)
                    .padStart(
                        2,
                        "0"
                    );


            const content =
                document.createElement(
                    "div"
                );


            content.className =
                "suggestion-content";


            const header =
                document.createElement(
                    "div"
                );


            header.className =
                "suggestion-header";


            const title =
                document.createElement(
                    "h3"
                );


            title.textContent =
                suggestion.skill ||
                "Resume Improvement";


            const priority =
                document.createElement(
                    "span"
                );


            priority.className =
                `priority ${
                    suggestion.priority ||
                    "low"
                }`;


            priority.textContent =
                suggestion.priority ||
                "low";


            header.appendChild(
                title
            );


            header.appendChild(
                priority
            );


            const message =
                document.createElement(
                    "p"
                );


            message.textContent =
                suggestion.message ||
                "No additional information available.";


            content.appendChild(
                header
            );


            content.appendChild(
                message
            );


            card.appendChild(
                number
            );


            card.appendChild(
                content
            );


            suggestionsResults.appendChild(
                card
            );

        }
    );

}


function updateScoreMessage(
    score
) {

    if (score >= 80) {

        scoreMessage.textContent =
            "Excellent match. Your resume aligns strongly with this role.";

    } else if (score >= 60) {

        scoreMessage.textContent =
            "Good match. A few improvements could strengthen your resume.";

    } else if (score >= 40) {

        scoreMessage.textContent =
            "Moderate match. Consider adding relevant skills and experience.";

    } else {

        scoreMessage.textContent =
            "Low match. Your resume may need significant tailoring for this role.";

    }

}