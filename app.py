import streamlit as st

from model import (
    extract_text,
    extract_skills,
    calculate_match
)

st.set_page_config(
    page_title="AI Resume Screening System",
    page_icon="📄",
    layout="wide"
)

st.title("📄 AI Resume Screening System")

st.write(
    "Upload your resume and compare it with the Job Description."
)

uploaded_file = st.file_uploader(
    "Upload Resume (PDF)",
    type=["pdf"]
)

job_description = st.text_area(
    "Paste Job Description Here",
    height=200
)

if st.button("Analyze Resume"):

    if uploaded_file is not None and job_description:

        resume_text = extract_text(uploaded_file)

        skills = extract_skills(resume_text)

        score = calculate_match(
            resume_text,
            job_description
        )

        st.success("Resume Analyzed Successfully")

        st.subheader("🎯 Resume Match Score")

        st.metric(
            "Matching Percentage",
            f"{score}%"
        )

        st.subheader("🛠 Skills Found")

        if skills:

            for skill in skills:
                st.write(f"✅ {skill}")

        else:
            st.warning("No skills found.")

        st.subheader("📄 Resume Preview")

        st.text_area(
            "Extracted Resume Text",
            resume_text,
            height=250
        )

    else:

        st.error(
            "Please upload resume and enter job description."
        )