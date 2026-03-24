# app.py
import streamlit as st
from resume_parser import parse_resume
from skill_matcher import match_skills
from utils import extract_skills_from_jd, get_missing_skills, generate_suggestions
from fpdf import FPDF

st.set_page_config(page_title="AI Resume Analyzer", layout="centered")
st.title("AI Resume Analyzer")
st.write("Analyze resumes with ATS scoring based on job description")

uploaded_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])
job_desc = st.text_area("Paste Job Description")

def generate_pdf(data, job_skills, matched, missing, score, suggestions):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", "B", 16)
    pdf.cell(0, 10, "AI Resume Analyzer Report", ln=True, align="C")

    pdf.set_font("Arial", "", 12)
    pdf.ln(5)
    pdf.cell(0, 10, f"Candidate Name: {data['name']}", ln=True)
    pdf.cell(0, 10, f"Email: {data['email']}", ln=True)
    pdf.cell(0, 10, f"Phone: {data.get('phone','Not detected')}", ln=True)
    pdf.cell(0, 10, f"LinkedIn: {data.get('linkedin','Not provided')}", ln=True)
    pdf.cell(0, 10, f"GitHub: {data.get('github','Not provided')}", ln=True)

    pdf.ln(5)
    pdf.cell(0, 10, "Job Required Skills:", ln=True)
    for skill in job_skills:
        mark = "Matched" if skill in matched else "Missing"
        pdf.cell(0, 10, f"{mark}: {skill}", ln=True)

    pdf.ln(5)
    pdf.cell(0, 10, f"ATS Score: {score:.1f}%", ln=True)

    pdf.ln(5)
    pdf.cell(0, 10, "Suggestions:", ln=True)
    for s in suggestions:
        pdf.multi_cell(0, 10, "- " + s)

    filename = "ATS_Report.pdf"
    pdf.output(filename)
    return filename

if uploaded_file and job_desc:
    with open("resume.pdf", "wb") as f:
        f.write(uploaded_file.read())

    data = parse_resume("resume.pdf")
    job_skills = extract_skills_from_jd(job_desc)
    score, matched = match_skills(data["skills"], job_skills)
    missing_skills = get_missing_skills(data["skills"], job_skills)
    suggestions = generate_suggestions(score, missing_skills)

    # Display candidate info
    st.subheader("Candidate Info")
    st.write("Name:", data["name"])
    st.write("Email:", data["email"])
    st.write("Phone:", data.get("phone","Not detected"))
    st.write("LinkedIn:", data.get("linkedin","Not provided"))
    st.write("GitHub:", data.get("github","Not provided"))

    st.subheader("Job Required Skills")
    for skill in job_skills:
        if skill in matched:
            st.success(f"{skill} — Matched")
        else:
            st.error(f"{skill} — Missing")

    st.subheader("ATS Score")
    if score >= 80:
        st.success(f"{score:.1f}% — Strong Match")
    elif score >= 50:
        st.warning(f"{score:.1f}% — Moderate Match")
    else:
        st.error(f"{score:.1f}% — Weak Match")

    st.subheader("Suggestions")
    for s in suggestions:
        st.write("- " + s)

    # PDF download
    pdf_file = generate_pdf(data, job_skills, matched, missing_skills, score, suggestions)
    with open(pdf_file, "rb") as f:
        st.download_button("Download ATS Report PDF", f, file_name="ATS_Report.pdf")