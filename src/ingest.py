"""
Resume Ingest Module
Handles reading and extracting text from resume files
"""

import os
from pathlib import Path
import re


def read_resume_file(file_path: str) -> str:
    """
    Read resume file and extract text
    
    Args:
        file_path: Path to resume file (.txt, .pdf, .docx)
    
    Returns:
        Extracted and cleaned text
    """
    file_path = Path(file_path)
    
    if not file_path.exists():
        raise FileNotFoundError(f"Resume file not found: {file_path}")
    
    # For .txt files
    if file_path.suffix.lower() == ".txt":
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            text = f.read()
    
    # For .pdf files - using simple extraction (requires pdfplumber)
    elif file_path.suffix.lower() == ".pdf":
        try:
            import pdfplumber
            with pdfplumber.open(file_path) as pdf:
                text = ""
                for page in pdf.pages:
                    text += page.extract_text() + "\n"
        except ImportError:
            print("pdfplumber not installed. Skipping PDF processing.")
            text = ""
    
    # For .docx files - using python-docx
    elif file_path.suffix.lower() == ".docx":
        try:
            from docx import Document
            doc = Document(file_path)
            text = "\n".join([para.text for para in doc.paragraphs])
        except ImportError:
            print("python-docx not installed. Skipping DOCX processing.")
            text = ""
    
    else:
        raise ValueError(f"Unsupported file format: {file_path.suffix}")
    
    # Clean and normalize text
    text = clean_text(text)
    return text


def clean_text(text: str) -> str:
    """
    Clean and normalize resume text
    
    Args:
        text: Raw resume text
    
    Returns:
        Cleaned text
    """
    # Remove URLs
    text = re.sub(r'http\S+|www.\S+', '', text)
    
    # Remove email addresses
    text = re.sub(r'\S+@\S+', '', text)
    
    # Remove special characters but keep basic punctuation
    text = re.sub(r'[^a-zA-Z0-9\s\+\#\.\-\(\)]', ' ', text)
    
    # Remove extra whitespace
    text = re.sub(r'\s+', ' ', text).strip()
    
    return text


def read_job_description(file_path: str) -> str:
    """
    Read job description file
    
    Args:
        file_path: Path to job description file
    
    Returns:
        Job description text
    """
    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
        text = f.read()
    
    return clean_text(text)


def extract_must_haves_from_jd(jd_text: str, skills_db: dict) -> list:
    """
    Extract must-have skills from job description based on keywords
    
    Args:
        jd_text: Job description text
        skills_db: Skills database dictionary
    
    Returns:
        List of must-have skills
    """
    must_haves = []
    jd_lower = jd_text.lower()
    
    # Keywords that indicate "must-have"
    must_have_keywords = ["required", "must", "must-have", "mandatory"]
    
    for skill, skill_name in skills_db.items():
        # Check if skill mentioned in must-have section
        for keyword in must_have_keywords:
            if keyword in jd_lower:
                # Find text around the keyword
                pattern = f"{keyword}.*?\\n"
                matches = re.findall(pattern, jd_lower)
                for match in matches:
                    if skill in match:
                        must_haves.append(skill_name)
                        break
    
    return list(set(must_haves))  # Remove duplicates


if __name__ == "__main__":
    # Test the module
    test_file = "sample_resume.txt"
    if os.path.exists(test_file):
        text = read_resume_file(test_file)
        print("Extracted text (first 200 chars):")
        print(text[:200])
    else:
        print(f"Test file {test_file} not found")
