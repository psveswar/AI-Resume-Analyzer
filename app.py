import streamlit as st

from resume_analyzer import (
    extract_text_from_pdf,
    detect_skills,
    calculate_match,
    find_missing_skills,
    find_matching_skills,
    generate_suggestions
)


# --------------------------------
# Page Configuration
# --------------------------------

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="🤖",
    layout="wide"
)


# --------------------------------
# Header
# --------------------------------

st.title("🤖 AI Resume Analyzer")

st.write(
    "Analyze your resume against a job description "
    "using Python and NLP."
)

st.divider()


# --------------------------------
# Sidebar
# --------------------------------

st.sidebar.title("📌 Project")

st.sidebar.write(
    """
    AI Resume Analyzer

    Built with:

    🐍 Python
    🧠 NLP
    📄 PDF Processing
    🌐 Streamlit

    No API Key Required.
    100% Local Processing.
    """
)


# --------------------------------
# Upload Resume
# --------------------------------

st.header("📄 Upload Your Resume")

uploaded_file = st.file_uploader(
    "Upload PDF Resume",
    type=["pdf"]
)


# --------------------------------
# Job Description
# --------------------------------

st.header("💼 Job Description")

job_description = st.text_area(
    "Paste the job description here:",
    height=250,
    placeholder=(
        "Example:\n"
        "We are looking for a Python Developer "
        "with Python, SQL, Django and Git skills."
    )
)


# --------------------------------
# Analyze Button
# --------------------------------

if st.button(
    "🔍 Analyze Resume",
    use_container_width=True
):

    if uploaded_file is None:

        st.warning(
            "⚠️ Please upload your resume PDF."
        )

    elif not job_description.strip():

        st.warning(
            "⚠️ Please enter a job description."
        )

    else:

        # ----------------------------
        # Extract Resume Text
        # ----------------------------

        with st.spinner(
            "📄 Extracting resume text..."
        ):

            resume_text = extract_text_from_pdf(
                uploaded_file
            )


        if not resume_text.strip():

            st.error(
                "❌ Could not extract text from this PDF."
            )

            st.stop()


        # ----------------------------
        # Detect Skills
        # ----------------------------

        resume_skills = detect_skills(
            resume_text
        )

        job_skills = detect_skills(
            job_description
        )


        # ----------------------------
        # Matching Skills
        # ----------------------------

        matching_skills = find_matching_skills(
            resume_skills,
            job_skills
        )


        # ----------------------------
        # Missing Skills
        # ----------------------------

        missing_skills = find_missing_skills(
            resume_skills,
            job_skills
        )


        # ----------------------------
        # Match Percentage
        # ----------------------------

        match_percentage = calculate_match(
            resume_skills,
            job_skills
        )


        # ----------------------------
        # Suggestions
        # ----------------------------

        suggestions = generate_suggestions(
            match_percentage,
            missing_skills,
            resume_skills
        )


        # =================================
        # RESULTS
        # =================================

        st.success(
            "✅ Resume analysis completed!"
        )


        st.header("📊 Resume Analysis")


        # ----------------------------
        # Metrics
        # ----------------------------

        col1, col2, col3 = st.columns(3)


        with col1:

            st.metric(
                "🎯 Match Percentage",
                f"{match_percentage}%"
            )


        with col2:

            st.metric(
                "🧠 Resume Skills",
                len(resume_skills)
            )


        with col3:

            st.metric(
                "❌ Missing Skills",
                len(missing_skills)
            )


        # ----------------------------
        # Progress Bar
        # ----------------------------

        st.subheader("🎯 Job Match")

        st.progress(
            min(int(match_percentage), 100)
        )


        # ----------------------------
        # Matching Skills
        # ----------------------------

        st.subheader(
            "✅ Matching Skills"
        )

        if matching_skills:

            for skill in matching_skills:

                st.write(
                    f"🟢 {skill.title()}"
                )

        else:

            st.info(
                "No matching skills detected."
            )


        # ----------------------------
        # Missing Skills
        # ----------------------------

        st.subheader(
            "❌ Missing Skills"
        )

        if missing_skills:

            for skill in missing_skills:

                st.write(
                    f"🔴 {skill.title()}"
                )

        else:

            st.success(
                "🎉 No major missing skills detected!"
            )


        # ----------------------------
        # Resume Skills
        # ----------------------------

        st.subheader(
            "🧠 Skills Detected in Resume"
        )

        if resume_skills:

            st.write(
                ", ".join(
                    skill.title()
                    for skill in resume_skills
                )
            )

        else:

            st.info(
                "No predefined skills detected."
            )


        # ----------------------------
        # Job Skills
        # ----------------------------

        st.subheader(
            "💼 Skills Detected in Job Description"
        )

        if job_skills:

            st.write(
                ", ".join(
                    skill.title()
                    for skill in job_skills
                )
            )

        else:

            st.info(
                "No predefined skills detected."
            )


        # ----------------------------
        # Improvement Suggestions
        # ----------------------------

        st.header(
            "💡 Resume Improvement Suggestions"
        )

        for suggestion in suggestions:

            st.write(
                f"👉 {suggestion}"
            )


        # ----------------------------
        # Resume Text
        # ----------------------------

        with st.expander(
            "📃 View Extracted Resume Text"
        ):

            st.text_area(
                "Extracted Text",
                resume_text,
                height=400
            )
