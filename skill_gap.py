
from skill_extractor import extract_skills


def analyze_skill_gap(resume_text, required_skills):

    student_skills = set(extract_skills(resume_text))
    required_skills = {
        skill.lower() for skill in required_skills
    }

    matched = student_skills.intersection(required_skills)
    missing = required_skills - student_skills

    coverage = (
        len(matched) / len(required_skills) * 100
        if required_skills else 0
    )

    return {
        "matched_skills": sorted(matched),
        "missing_skills": sorted(missing),
        "coverage": round(coverage, 2)
    }
