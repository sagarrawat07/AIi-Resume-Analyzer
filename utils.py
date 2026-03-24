# utils.py
def extract_skills_from_jd(jd_text):
    keywords = [
        "python","java","c++","machine learning","deep learning","sql",
        "data analysis","html","css","javascript","react","nlp",
        "tensorflow","pandas","numpy","git","docker","kubernetes"
    ]
    jd_text = jd_text.lower()
    return [skill for skill in keywords if skill in jd_text]

def get_missing_skills(resume_skills, job_skills):
    return list(set(job_skills) - set(resume_skills))

def generate_suggestions(score, missing_skills):
    suggestions = []
    if score < 50:
        suggestions.append("Your resume is not well aligned with the job role.")
    if missing_skills:
        suggestions.append("Consider adding these skills: " + ", ".join(missing_skills))
    suggestions.append("Highlight relevant projects and experience.")
    suggestions.append("Include GitHub and LinkedIn links.")
    return suggestions