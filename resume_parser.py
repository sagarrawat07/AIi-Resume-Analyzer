# resume_parser.py
import spacy
import re
import fitz  # PyMuPDF

nlp = spacy.load("en_core_web_sm")

def parse_resume(file):
    text = ""
    with fitz.open(file) as doc_pdf:
        for page in doc_pdf:
            text += page.get_text()

    text_lower = text.lower()
    doc = nlp(text)

    # Skills detection
    keywords = [
        "python","java","c++","machine learning","deep learning","sql",
        "data analysis","html","css","javascript","react","nlp",
        "tensorflow","pandas","numpy","git","docker","kubernetes"
    ]
    skills = [skill for skill in keywords if skill in text_lower]

    # Name
    name = None
    for ent in doc.ents:
        if ent.label_ == "PERSON":
            name = ent.text
            break
    if not name:
        first_words = text.strip().split("\n")[0].split()
        name = " ".join(first_words[:2]) if first_words else None

    # Email
    email_match = re.search(r'\b[\w.-]+@[\w.-]+\.\w{2,4}\b', text)
    email = email_match.group() if email_match else None

    # Phone
    phone_match = re.search(r'(\+?\d{1,3}[-.\s]?|\()?(\d{10}|\d{3}[-.\s]\d{3}[-.\s]\d{4})', text)
    phone = phone_match.group() if phone_match else None

    # LinkedIn
    linkedin_match = re.search(r'(https?://)?(www\.)?linkedin\.com/in/\S+', text)
    linkedin = linkedin_match.group() if linkedin_match else None

    # GitHub
    github_match = re.search(r'(https?://)?(www\.)?github\.com/\S+', text)
    github = github_match.group() if github_match else None

    return {
        "name": name,
        "email": email,
        "phone": phone,
        "linkedin": linkedin,
        "github": github,
        "skills": list(set(skills)),
        "text": text
    }