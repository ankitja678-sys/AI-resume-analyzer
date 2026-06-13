"""Streamlit entry point for the AI Resume Analyzer MVP.

This file owns the user interface: PDF upload, text extraction trigger,
Gemini analysis trigger, and rendering the final resume feedback sections.
"""

from __future__ import annotations

import streamlit as st

from analyzer import analyze_resume
from resume_parser import extract_text_from_pdf


st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon=":page_facing_up:",
    layout="centered",
)


def render_analysis(analysis: dict[str, any]) -> None:
    """Render Gemini's structured resume analysis in Streamlit sections."""
    section_titles = {
        "professional_summary": "Professional Summary",
        "technical_skills": "Technical Skills",
        "strengths": "Strengths",
        "weaknesses": "Weaknesses",
        "improvement_suggestions": "Resume Improvement Suggestions",
    }

    for key, title in section_titles.items():
        st.subheader(title)
        data = analysis.get(key)
        
        if not data:
            st.write("No details returned.")
        elif isinstance(data, list):
            # 🌟 FIX: Agar data list/array hai, toh har ek point ko bullet point mein dikhayein
            for item in data:
                st.markdown(f"- {item}")
        else:
            # Agar data normal string hai, toh simple write karein
            st.write(data)


st.title("AI Resume Analyzer")
st.caption("Upload a PDF resume and get a simple Gemini-powered analysis.")

uploaded_resume = st.file_uploader("Upload resume PDF", type=["pdf"])

if uploaded_resume:
    st.success(f"Uploaded: {uploaded_resume.name}")

    with st.expander("Extracted Resume Text", expanded=False):
        with st.spinner("Extracting text from PDF..."):
            resume_text = extract_text_from_pdf(uploaded_resume)
        st.text_area("Resume text", resume_text, height=260, label_visibility="collapsed")

    analyze_clicked = st.button("Analyze Resume", type="primary", use_container_width=True)

    if analyze_clicked:
        if not resume_text.strip():
            st.error("Could not extract readable text from this PDF.")
        else:
            with st.spinner("Analyzing resume with Gemini..."):
                try:
                    result = analyze_resume(resume_text)
                except ValueError as error:
                    st.error(str(error))
                except Exception as error:
                    st.error(f"Resume analysis failed: {error}")
                else:
                    st.divider()
                    render_analysis(result)
else:
    st.info("Upload a PDF resume to begin.")
