from fpdf import FPDF

pdf = FPDF()
pdf.add_page()
pdf.set_font("Arial", "B", 16)
pdf.cell(0, 10, "Rahul Sharma", ln=True)
pdf.set_font("Arial", "", 12)
pdf.cell(0, 10, "Email: rahulsharma@gmail.com", ln=True)
pdf.cell(0, 10, "Phone: +91-9876543210", ln=True)
pdf.cell(0, 10, "LinkedIn: https://www.linkedin.com/in/rahulsharma", ln=True)
pdf.cell(0, 10, "GitHub: https://github.com/rahulsharma", ln=True)

pdf.ln(5)
pdf.set_font("Arial", "B", 14)
pdf.cell(0, 10, "Skills", ln=True)
pdf.set_font("Arial", "", 12)
skills = ["Python", "Java", "C++", "Machine Learning", "Deep Learning", "NLP",
          "SQL", "Data Analysis", "Pandas", "NumPy", "Git", "Docker", "Kubernetes", "TensorFlow"]
pdf.multi_cell(0, 8, ", ".join(skills))

pdf.ln(5)
pdf.set_font("Arial", "B", 14)
pdf.cell(0, 10, "Projects", ln=True)
pdf.set_font("Arial", "", 12)
projects = [
    "1. Sentiment Analysis using NLP and Python",
    "2. Predictive Analytics with Machine Learning",
    "3. Image Classification with Deep Learning (TensorFlow)",
    "4. Data Cleaning and Visualization in Pandas & NumPy"
]
for p in projects:
    pdf.cell(0, 8, p, ln=True)

pdf.ln(5)
pdf.set_font("Arial", "B", 14)
pdf.cell(0, 10, "Education", ln=True)
pdf.set_font("Arial", "", 12)
pdf.multi_cell(0, 8, "BCA in Artificial Intelligence & Machine Learning\nXYZ University, India")

pdf.output("sample_ai_resume.pdf")
print("Sample AI/ML resume created: sample_ai_resume.pdf")