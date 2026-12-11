
import plotly.express as px
import pandas as pd


def create_skill_chart(skills):

    if not skills:
        return None

    df = pd.DataFrame({
        "Skill": skills,
        "Count": [1] * len(skills)
    })

    fig = px.bar(
        df,
        x="Skill",
        y="Count",
        title="Your Technical Skills",
        text="Skill"
    )

    fig.update_layout(
        showlegend=False,
        xaxis_title="",
        yaxis_title="Detected"
    )

    return fig


def create_match_chart(report):

    if not report:
        return None

    df = pd.DataFrame([
        {
            "Internship": item["job"]["title"],
            "Score": item["job"]["score"]
        }
        for item in report
    ])

    fig = px.bar(
        df,
        x="Internship",
        y="Score",
        color="Score",
        text="Score",
        title="Internship Match Comparison",
        range_y=[0, 100]
    )

    fig.update_layout(
        xaxis_title="Internship",
        yaxis_title="Recommendation Score (%)"
    )

    return fig


def create_skill_gap_chart(gap):

    df = pd.DataFrame({
        "Category": ["Matched Skills", "Missing Skills"],
        "Count": [
            len(gap["matched_skills"]),
            len(gap["missing_skills"])
        ]
    })

    fig = px.pie(
        df,
        names="Category",
        values="Count",
        title="Skill Coverage",
        hole=0.5
    )

    return fig
