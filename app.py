import streamlit as st
from tempfile import NamedTemporaryFile

from src.parser import extract_text
from src.extractor import extract_skills, extract_keywords_spacy
from src.matcher import semantic_similarity, keyword_overlap
from src.generator import generate_tailored_resume
from src.utils import save_output

st.set_page_config(page_title="Resume Matcher", layout="wide")
st.title("AI Resume Matcher and ATS Optimizer")

st.write("Upload your master resume and paste a job description.")

uploaded_file = st.file_uploader("Upload Resume (PDF / DOCX / TXT)", type=["pdf", "docx", "txt"])
jd_text = st.text_area("Paste Job Description", height=250)

if st.button("Analyze Resume"):
    if not uploaded_file or not jd_text.strip():
        st.warning("Please upload a resume and paste a job description.")
    else:
        with NamedTemporaryFile(delete=False, suffix=f".{uploaded_file.name.split('.')[-1]}") as tmp:
            tmp.write(uploaded_file.read())
            tmp_path = tmp.name

        resume_text = extract_text(tmp_path)

        resume_skills = extract_skills(resume_text)
        jd_skills = extract_skills(jd_text)

        jd_keywords = extract_keywords_spacy(jd_text, top_n=20)

        sim_score = semantic_similarity(resume_text, jd_text)
        overlap_result = keyword_overlap(resume_skills, jd_skills)

        tailored_output = generate_tailored_resume(
            master_resume=resume_text,
            matched_skills=overlap_result["matched_skills"],
            missing_skills=overlap_result["missing_skills"],
            jd_keywords=jd_keywords
        )

        output_path = save_output(tailored_output)

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("Scores")
            st.metric("Semantic Match Score", f"{sim_score}%")
            st.metric("ATS Keyword Score", f"{overlap_result['ats_keyword_score']}%")

            st.subheader("Matched Skills")
            st.write(overlap_result["matched_skills"] or ["None"])

            st.subheader("Missing Skills")
            st.write(overlap_result["missing_skills"] or ["None"])

        with col2:
            st.subheader("Top JD Keywords")
            st.write(jd_keywords)

            st.subheader("Tailored Resume Suggestions")
            st.text_area("Generated Output", tailored_output, height=400)

        with open(output_path, "r", encoding="utf-8") as f:
            st.download_button(
                label="Download Tailored Resume Suggestions",
                data=f.read(),
                file_name="tailored_resume.txt",
                mime="text/plain"
            )