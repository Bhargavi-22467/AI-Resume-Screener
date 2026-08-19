SKILL_ALIASES = {

    "python": [
        "python"
    ],

    "java": [
        "java"
    ],

    "machine learning": [
        "machine learning",
        "ml",
        "machine-learning"
    ],

    "deep learning": [
        "deep learning",
        "dl"
    ],

    "artificial intelligence": [
        "artificial intelligence",
        "ai"
    ],

    "natural language processing": [
        "natural language processing",
        "nlp"
    ],

    "computer vision": [
        "computer vision",
        "cv"
    ],

    "scikit-learn": [
        "scikit-learn",
        "scikit learn",
        "sklearn"
    ],

    "tensorflow": [
        "tensorflow"
    ],

    "pytorch": [
        "pytorch"
    ],

    "pandas": [
        "pandas"
    ],

    "numpy": [
        "numpy"
    ],

    "sql": [
        "sql",
        "mysql",
        "postgresql"
    ],

    "git": [
        "git"
    ],

    "github": [
        "github"
    ],

    "docker": [
        "docker"
    ],

    "aws": [
        "aws",
        "amazon web services"
    ],

    "azure": [
        "azure",
        "microsoft azure"
    ],

    "html": [
        "html"
    ],

    "css": [
        "css"
    ],

    "javascript": [
        "javascript",
        "js"
    ],

    "react": [
        "react",
        "reactjs",
        "react.js"
    ],

    "node.js": [
        "node.js",
        "nodejs",
        "node"
    ],

    "flask": [
        "flask"
    ],

    "django": [
        "django"
    ],

    "fastapi": [
        "fastapi"
    ],

    "streamlit": [
        "streamlit"
    ],

    "power bi": [
        "power bi",
        "powerbi"
    ],

    "tableau": [
        "tableau"
    ]
}


def extract_skills(text):

    text = text.lower()

    found_skills = []

    for standard_skill, aliases in SKILL_ALIASES.items():

        for alias in aliases:

            if alias in text:

                found_skills.append(
                    standard_skill
                )

                break

    return sorted(
        set(found_skills)
    )