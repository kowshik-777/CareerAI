import os

# Disable Hugging Face Hub kernels
os.environ["USE_HUB_KERNELS"] = "0"

from sentence_transformers import SentenceTransformer, util

print("Loading CareerAI model...")

model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2",
    use_kernels=False,
    model_kwargs={"use_kernels": False}
)

# Skills our first version can recognize
SKILLS = [
    "python", "java", "c", "c++", "sql",
    "machine learning", "deep learning",
    "artificial intelligence", "data analysis",
    "pandas", "numpy", "scikit-learn",
    "html", "css", "javascript",
    "react", "flask", "django",
    "tensorflow", "pytorch",
    "git", "excel", "power bi"
]


def extract_skills(text):
    """Extract known skills from text."""
    text = text.lower()

    found_skills = []

    for skill in SKILLS:
        if skill in text:
            found_skills.append(skill)

    return found_skills


def calculate_match(resume, job, career_goal):
    """Calculate resume and internship matching scores."""

    # 1. Semantic similarity
    embeddings = model.encode(
        [resume, job["description"], career_goal, job["title"]],
        convert_to_tensor=True
    )

    semantic_score = util.cos_sim(
        embeddings[0], embeddings[1]
    ).item()

    semantic_score = max(0, min(1, semantic_score))

    # 2. Skill matching
    resume_skills = set(extract_skills(resume))
    required_skills = set(job["skills"])

    if required_skills:
        matched_skills = resume_skills.intersection(required_skills)
        skill_score = len(matched_skills) / len(required_skills)
    else:
        matched_skills = set()
        skill_score = 0

    # 3. Career goal relevance
    goal_score = util.cos_sim(
        embeddings[2], embeddings[3]
    ).item()

    goal_score = max(0, min(1, goal_score))

    # Combined recommendation score
    final_score = (
        0.55 * semantic_score +
        0.35 * skill_score +
        0.10 * goal_score
    ) * 100

    missing_skills = required_skills - resume_skills

    return {
        "title": job["title"],
        "company": job["company"],
        "score": round(final_score, 2),
        "semantic_score": round(semantic_score * 100, 2),
        "skill_score": round(skill_score * 100, 2),
        "goal_score": round(goal_score * 100, 2),
        "matched_skills": sorted(matched_skills),
        "missing_skills": sorted(missing_skills)
    }


def recommend_jobs(resume, jobs, career_goal):
    """Rank internships by matching score."""

    results = []

    for job in jobs:
        result = calculate_match(resume, job, career_goal)
        results.append(result)

    results.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return results


# --------------------------------
# SAMPLE TEST DATA
# --------------------------------

sample_resume = """
Computer Science Engineering student.
Skills include Python, Java, SQL, Pandas,
NumPy, Machine Learning, HTML, CSS and JavaScript.
Interested in artificial intelligence and data science.
"""

career_goal = "AI and Machine Learning Intern"

jobs = [
    {
        "title": "Machine Learning Intern",
        "company": "Tech Solutions",
        "description": """
        Looking for a machine learning intern.
        Candidates should know Python, machine learning,
        pandas, numpy and scikit-learn.
        Knowledge of data analysis is preferred.
        """,
        "skills": [
            "python", "machine learning", "pandas",
            "numpy", "scikit-learn", "data analysis"
        ]
    },
    {
        "title": "Frontend Developer Intern",
        "company": "Web Creators",
        "description": """
        Work on frontend web development.
        Required skills include HTML, CSS,
        JavaScript and React.
        """,
        "skills": [
            "html", "css", "javascript", "react"
        ]
    },
    {
        "title": "Python Developer Intern",
        "company": "Code Labs",
        "description": """
        Develop Python applications and work
        with SQL databases, Flask and Django.
        Basic programming knowledge is required.
        """,
        "skills": [
            "python", "sql", "flask", "django", "git"
        ]
    }
]


# --------------------------------
# RUN CAREERAI
# --------------------------------

if __name__ == "__main__":

    recommendations = recommend_jobs(
        sample_resume,
        jobs,
        career_goal
    )

    print("\n========== CAREERAI RESULTS ==========")

    for index, result in enumerate(recommendations, start=1):

        print(f"\nRank: {index}")
        print("Internship:", result["title"])
        print("Company:", result["company"])
        print("Match Score:", result["score"], "%")
        print("Semantic Score:", result["semantic_score"], "%")
        print("Skill Score:", result["skill_score"], "%")
        print("Career Goal Score:", result["goal_score"], "%")
        print("Matched Skills:", result["matched_skills"])
        print("Missing Skills:", result["missing_skills"])

    print("\nCareerAI recommendation completed!")
