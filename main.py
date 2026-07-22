import streamlit as st
import google.generativeai as genai

# Configure Gemini
genai.configure(api_key="ADD-YOUR-API-KEY-HERE")
model = genai.GenerativeModel("gemini-2.5-flash-lite")

# App title
st.title("AI Job Application Assistant")
st.subheader("Tailor your resume and cover letter to any job instantly")

# Input fields
job_description = st.text_area("📋 Paste the Job Description here:", height=200)
resume_bullets = st.text_area("📄 Paste your current Resume Bullets here:", height=200)

# Button
if st.button("Generate Application Materials"):
    if job_description and resume_bullets:
        with st.spinner("The program is working..."):
            prompt = f"""
            You are an expert career coach and resume writer.

            Given this job description:
            {job_description}

            And these current resume bullets:
            {resume_bullets}

            Please provide:
            1. TAILORED RESUME BULLETS - Rewrite the resume bullets to match the job description keywords and requirements
            2. COVER LETTER - Write a professional cover letter for this position

            Format clearly with headers for each section.
            """

            response = model.generate_content(prompt)

            st.success("Done!")
            st.markdown("## Your Tailored Application Materials")
            st.markdown(response.text)
    else:
        st.warning("Please fill in both fields before generating.")