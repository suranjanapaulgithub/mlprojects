import fitz  # PyMuPDF
import re

# ---------- Step 1: Extract text from PDF ----------
def extract_text_from_pdf(pdf_path):
    doc = fitz.open(pdf_path)
    text = ""
    for page in doc:
        text += page.get_text()
    return text.lower()

# ---------- Step 2: Extract text from TXT ----------
def extract_text_from_txt(txt_path):
    with open(txt_path, 'r', encoding='utf-8') as file:
        return file.read().lower()

# ---------- Step 3: Extract keywords ----------
def extract_keywords(text):
    words = re.findall(r'\b[a-zA-Z][a-zA-Z0-9\+\#\.]*\b', text)
    return set(words)

# ---------- Step 4: Compare JD with Resume ----------
def compare_resume_with_jd(resume_text, jd_text):
    resume_keywords = extract_keywords(resume_text)
    jd_keywords = extract_keywords(jd_text)

    common_keywords = resume_keywords & jd_keywords
    missing_keywords = jd_keywords - resume_keywords

    match_score = round(len(common_keywords) / len(jd_keywords) * 100, 2)
    return match_score, sorted(missing_keywords)

# ---------- Step 5: Run the checks ----------
resume_text = extract_text_from_pdf("resume.pdf")

roles = {
    "Data Analyst": "jd_data_analyst.txt",
    "AI/ML Engineer": "jd_ml_engineer.txt"
}

for role, file_name in roles.items():
    jd_text = extract_text_from_txt(file_name)
    score, missing = compare_resume_with_jd(resume_text, jd_text)

    print(f"\nRole: {role}")
    print(f"Match Score: {score}%")
    print(f"Missing Skills: {', '.join(missing)}")
