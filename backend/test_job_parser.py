from app.services.job_parser import parse_job_description


job_text = """
Python Developer

We are looking for a Python developer with experience
in Django, REST API, PostgreSQL, Docker and Git.
"""


job = parse_job_description(job_text)

print("\n----- JOB DESCRIPTION -----")
print("Title:", job.title)

print("\nRequired Skills:")

for skill in job.skills:
    print("-", skill)