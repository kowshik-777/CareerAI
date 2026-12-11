
from skill_extractor import extract_skills
from skill_gap import analyze_skill_gap


def test_skill_extraction():

    text = "Python, Java, SQL and Machine Learning"

    skills = extract_skills(text)

    assert "python" in skills
    assert "java" in skills
    assert "sql" in skills


def test_skill_gap():

    resume = "Python and SQL programming"

    required = [
        "python",
        "sql",
        "machine learning"
    ]

    result = analyze_skill_gap(resume, required)

    assert "python" in result["matched_skills"]
    assert "sql" in result["matched_skills"]
    assert "machine learning" in result["missing_skills"]
    assert result["coverage"] == 66.67
