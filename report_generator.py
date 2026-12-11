
import pandas as pd
from io import BytesIO


def generate_csv_report(report):

    rows = []

    for item in report:

        job = item["job"]
        gap = item["skill_gap"]

        rows.append({
            "Internship": job["title"],
            "Company": job["company"],
            "Recommendation Score": job["score"],
            "Semantic Score": job["semantic_score"],
            "Skill Score": job["skill_score"],
            "Goal Score": job["goal_score"],
            "Matched Skills": ", ".join(
                gap["matched_skills"]
            ),
            "Missing Skills": ", ".join(
                gap["missing_skills"]
            )
        })

    df = pd.DataFrame(rows)

    output = BytesIO()
    df.to_csv(output, index=False)

    return output.getvalue()
