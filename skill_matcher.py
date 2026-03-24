# skill_matcher.py
def match_skills(resume_skills, job_skills):
    matched = list(set(resume_skills) & set(job_skills))
    score = (len(matched) / len(job_skills)) * 100 if job_skills else 0
    return score, matched