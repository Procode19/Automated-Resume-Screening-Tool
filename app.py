import streamlit as st
from pathlib import Path

st.set_page_config(page_title="Automated Resume Screening Tool")

st.title("📄 Automated Resume Screening Tool")

# Base directory
BASE_DIR = Path(__file__).resolve().parent

# Job description path
job_description_path = BASE_DIR / "data" / "job_description.txt"

# Read job description
try:
    with open(job_description_path, "r", encoding="utf-8") as f:
        job_description = f.read()

    st.subheader("Job Description")
    st.text_area("JD", job_description, height=200)

except FileNotFoundError:
    st.error("❌ job_description.txt not found inside data folder")

# Resume uploader
uploaded_file = st.file_uploader(
    "Upload Resume",
    type=["pdf", "txt", "docx"]
)

if uploaded_file:
    st.success(f"✅ Uploaded: {uploaded_file.name}")

    # Example placeholder
    st.subheader("Screening Result")

    st.write("Matching Score: 85%")
    st.write("Skills Found:")
    st.write("- Python")
    st.write("- Machine Learning")
    st.write("- NLP")