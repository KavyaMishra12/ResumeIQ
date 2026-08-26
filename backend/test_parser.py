from app.services.resume_parser import parse_resume


resume = parse_resume("resume.pdf")

print("\n========== RESUMEIQ ==========\n")

print("Email:", resume.email)
print("Phone:", resume.phone)
print("LinkedIn:", resume.linkedin)
print("GitHub:", resume.github)

print("\n----- SKILLS -----")

for category, skills in resume.skills.items():
    print(f"\n{category.upper()}")

    for skill in skills:
        print("-", skill)

print("\n----- EDUCATION -----")

for item in resume.education:
    print("-", item)

print("\n----- PROJECTS -----")

for project in resume.projects:
    print("\nProject:", project["name"])

    for description in project["description"]:
        print("-", description)

print("\n----- CERTIFICATIONS -----")

for item in resume.certifications:
    print("-", item)

print("\n----- EDUCATION -----")

for education in resume.education:
    print("\nInstitution:", education["institution"])
    print("Degree:", education["degree"])
    print("Field:", education["field"])
    print("Duration:", education["duration"])
    print("GPA:", education["gpa"])