
import re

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
    text = text.lower()
    found_skills = []

    for skill in SKILLS:
        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

        if re.search(pattern, text):
            found_skills.append(skill)

    return found_skills


if __name__ == "__main__":
    sample_text = """
    I know Python, Java, C, HTML, CSS,
    JavaScript, Machine Learning and SQL.
    """

    print("Extracted Skills:", extract_skills(sample_text))
