
from matcher import recommend_jobs
from skill_gap import analyze_skill_gap
from roadmap import generate_roadmap


def generate_career_report(resume_text, jobs, career_goal):

    recommendations = recommend_jobs(
        resume_text,
        jobs,
        career_goal
    )

    report = []

    for job in recommendations:

        gap = analyze_skill_gap(
            resume_text,
            job["missing_skills"] + job["matched_skills"]
        )

        roadmap = generate_roadmap(
            gap["missing_skills"]
        )

        report.append({
            "job": job,
            "skill_gap": gap,
            "roadmap": roadmap
        })

    return report
