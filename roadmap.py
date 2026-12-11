
LEARNING_RESOURCES = {
    "python": "Python fundamentals and problem solving",
    "sql": "SQL queries and database management",
    "machine learning": "Machine learning fundamentals",
    "deep learning": "Neural networks and deep learning",
    "pandas": "Data manipulation using Pandas",
    "numpy": "Numerical computing with NumPy",
    "scikit-learn": "ML algorithms using Scikit-learn",
    "html": "HTML and web page structure",
    "css": "CSS styling and responsive design",
    "javascript": "JavaScript fundamentals",
    "react": "React components and hooks",
    "git": "Git and GitHub version control",
    "flask": "Backend development using Flask",
    "django": "Web development using Django",
    "pytorch": "Deep learning using PyTorch",
    "tensorflow": "Deep learning using TensorFlow",
    "data analysis": "Exploratory data analysis"
}


def generate_roadmap(missing_skills):

    roadmap = []

    for skill in missing_skills:
        resource = LEARNING_RESOURCES.get(
            skill.lower(),
            f"Learn the fundamentals of {skill}"
        )

        roadmap.append({
            "skill": skill,
            "learning_topic": resource
        })

    return roadmap
