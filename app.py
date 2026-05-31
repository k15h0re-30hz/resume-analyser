import streamlit as st
import spacy
import re
import fitz  # PyMuPDF

# Load spaCy model
nlp = spacy.load("en_core_web_sm")

st.title("📄 Smart Resume Analyzer (PDF + Text)")

st.write("Upload a PDF resume or paste text below")

# -----------------------------
# File uploader
# -----------------------------
uploaded_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])

# -----------------------------
# Text input fallback
# -----------------------------
text_input = st.text_area("OR paste resume text here")

# -----------------------------
# Extract text from PDF
# -----------------------------
def extract_pdf_text(file):
    pdf = fitz.open(stream=file.read(), filetype="pdf")
    text = ""
    for page in pdf:
        text += page.get_text()
    return text

# -----------------------------
# Choose input source
# -----------------------------
resume_text = ""

if uploaded_file:
    resume_text = extract_pdf_text(uploaded_file)
    st.success("PDF uploaded successfully ✅")

elif text_input:
    resume_text = text_input

# -----------------------------
# NLP functions
# -----------------------------
def extract_email(text):
    pattern = r"[a-zA-Z0-9+_.-]+@[a-zA-Z0-9.-]+"
    match = re.findall(pattern, text)
    return match[0] if match else "Not found"

def extract_phone(text):
    pattern = r"\+?\d[\d\s\-]{8,15}"
    match = re.findall(pattern, text)
    return match[0] if match else "Not found"

SKILLS = [
    "python", "java", "c++", "sql", "machine learning",
    "nlp", "streamlit", "pandas", "numpy", "excel",
    "html", "css", "javascript"
]

def extract_skills(text):
    text = text.lower()
    return [skill for skill in SKILLS if skill in text]

# -----------------------------
# Analysis
# -----------------------------
if resume_text:

    doc = nlp(resume_text)

    email = extract_email(resume_text)
    phone = extract_phone(resume_text)
    skills = extract_skills(resume_text)

    entities = [(ent.text, ent.label_) for ent in doc.ents]

    st.subheader("📊 Resume Analysis")

    col1, col2 = st.columns(2)

    with col1:
        st.write("📧 Email:", email)
        st.write("📱 Phone:", phone)

    with col2:
        st.write("🔑 Skills:", skills if skills else "None detected")

    st.subheader("🧠 Named Entities (spaCy)")
    for ent, label in entities:
        st.write(f"{ent} → {label}")

    st.success("Analysis complete ✅")