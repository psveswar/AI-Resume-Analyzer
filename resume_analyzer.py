import re
from PyPDF2 import PdfReader


# --------------------------------
# Skills Database
# --------------------------------

SKILLS = [
    "python",
    "java",
    "c",
    "c++",
    "javascript",
    "typescript",
    "html",
    "css",
    "react",
    "angular",
    "node.js",
    "sql",
    "mysql",
    "mongodb",
    "postgresql",
    "git",
    "github",
    "django",
    "flask",
    "fastapi",
    "rest api",
    "machine learning",
    "deep learning",
    "artificial intelligence",
    "ai",
    "nlp",
    "natural language processing",
    "llm",
    "streamlit",
    "tensorflow",
    "pytorch",
    "pandas",
    "numpy",
    "matplotlib",
    "scikit-learn",
    "data analysis",
    "power bi",
    "excel",
    "aws",
    "azure",
    "docker",
    "linux"
]


# --------------------------------
# Extract Text From PDF
# --------------------------------

def extract_text_from_pdf(uploaded_file):

    reader = PdfReader(uploaded_file)

    text = ""

    for page in reader.pages:

        page_text = page.extract_text()

        if page_text:
            text += page_text + "\n"

    return text


# --------------------------------
# Detect Skills
# --------------------------------

def detect_skills(text):

    text = text.lower()

    detected_skills = []

    for skill in SKILLS:

        if skill in text:

            detected_skills.append(skill)

    return sorted(set(detected_skills))


# --------------------------------
# Calculate Match Percentage
# --------------------------------

def calculate_match(resume_skills, job_skills):

    if len(job_skills) == 0:

        return 0

    matching_skills = set(resume_skills) & set(job_skills)

    percentage = (
        len(matching_skills) /
        len(job_skills)
    ) * 100

    return round(percentage, 2)


# --------------------------------
# Find Missing Skills
# --------------------------------

def find_missing_skills(resume_skills, job_skills):

    missing = set(job_skills) - set(resume_skills)

    return sorted(missing)


# --------------------------------
# Find Matching Skills
# --------------------------------

def find_matching_skills(resume_skills, job_skills):

    matching = set(resume_skills) & set(job_skills)

    return sorted(matching)


# --------------------------------
# Generate Suggestions
# --------------------------------

def generate_suggestions(
    match_percentage,
    missing_skills,
    resume_skills
):

    suggestions = []

    if match_percentage < 40:

        suggestions.append(
            "Your resume has low alignment with the job description. "
            "Consider learning the important skills mentioned in the job."
        )

    elif match_percentage < 70:

        suggestions.append(
            "Your resume has moderate alignment. "
            "Adding missing technical skills and relevant projects can improve it."
        )

    else:

        suggestions.append(
            "Your resume has good alignment with the job description."
        )


    if missing_skills:

        skills_text = ", ".join(
            skill.title()
            for skill in missing_skills
        )

        suggestions.append(
            f"Consider learning or improving these skills: {skills_text}."
        )


    if "python" in resume_skills:

        suggestions.append(
            "Add a practical Python project to demonstrate your programming skills."
        )


    if "sql" in resume_skills:

        suggestions.append(
            "Mention database-related projects or SQL queries you have worked with."
        )


    if "machine learning" in resume_skills:

        suggestions.append(
            "Include ML projects with datasets, algorithms and evaluation metrics."
        )


    suggestions.append(
        "Use clear headings such as Skills, Projects, Education and Experience."
    )

    suggestions.append(
        "Use measurable achievements in your project descriptions whenever possible."
    )

    suggestions.append(
        "Keep your resume simple, professional and ATS-friendly."
    )

    return suggestions