"""
Skill and Entity Extraction Module
Extracts skills, experience, education, and other entities from resume text
"""

import re
from typing import Dict, List, Optional
from difflib import SequenceMatcher
from src.config import SKILLS_DATABASE, EDUCATION_LEVELS


def extract_skills(text: str, skills_db: Dict[str, str], threshold: float = 0.80) -> List[str]:
    """
    Extract skills from resume text using fuzzy matching
    
    Args:
        text: Resume text
        skills_db: Skills database dictionary
        threshold: Similarity threshold (0-1)
    
    Returns:
        List of extracted skills
    """
    text_lower = text.lower()
    extracted_skills = []
    found_skills = set()
    
    # Tokenize text into words
    words = re.findall(r'[a-zA-Z\+\#\.]+', text_lower)
    
    for skill, skill_name in skills_db.items():
        # Check for exact match
        if skill in text_lower:
            if skill_name not in found_skills:
                extracted_skills.append(skill_name)
                found_skills.add(skill_name)
        else:
            # Check for fuzzy match
            for word in words:
                similarity = SequenceMatcher(None, skill, word).ratio()
                if similarity >= threshold and len(skill) > 2:
                    if skill_name not in found_skills:
                        extracted_skills.append(skill_name)
                        found_skills.add(skill_name)
                        break
    
    return sorted(extracted_skills)


def extract_years_experience(text: str) -> Optional[float]:
    """
    Extract years of experience from resume text
    
    Args:
        text: Resume text
    
    Returns:
        Years of experience (or None if not found)
    """
    text_lower = text.lower()
    years = []
    
    # Pattern 1: "X years" or "X+ years"
    pattern1 = r'(\d+(?:\.\d+)?)\s*(?:\+)?\s*(?:years?|yrs?|y(?:\s|$))'
    matches = re.findall(pattern1, text_lower)
    years.extend([float(m) for m in matches])
    
    # Pattern 2: "X-Y years" (take the higher number)
    pattern2 = r'(\d+)\s*-\s*(\d+)\s*(?:years?|yrs?)'
    matches = re.findall(pattern2, text_lower)
    for m in matches:
        years.append(float(m[1]))
    
    return max(years) if years else None


def extract_education(text: str) -> Optional[str]:
    """
    Extract education level from resume text
    
    Args:
        text: Resume text
    
    Returns:
        Education level or None
    """
    text_lower = text.lower()
    
    for edu_level in EDUCATION_LEVELS.keys():
        if edu_level in text_lower:
            return edu_level.title()
    
    return None


def extract_name(text: str) -> Optional[str]:
    """
    Try to extract candidate name (usually at the beginning)
    
    Args:
        text: Resume text
    
    Returns:
        Probable name or None
    """
    lines = text.split('\n')
    
    if lines:
        first_line = lines[0].strip()
        # Check if first line looks like a name (all caps or title case, no special chars)
        if len(first_line) < 50 and re.match(r'^[A-Za-z\s]+$', first_line):
            return first_line
    
    return None


def extract_email(text: str) -> Optional[str]:
    """
    Extract email address from resume
    
    Args:
        text: Resume text
    
    Returns:
        Email address or None
    """
    match = re.search(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', text)
    return match.group(0) if match else None


def extract_phone(text: str) -> Optional[str]:
    """
    Extract phone number from resume
    
    Args:
        text: Resume text
    
    Returns:
        Phone number or None
    """
    # US phone number patterns
    patterns = [
        r'\b\d{3}[-.]?\d{3}[-.]?\d{4}\b',
        r'\b\(\d{3}\)\s*\d{3}[-.]?\d{4}\b',
        r'\b\+1?\s*\d{3}[-.]?\d{3}[-.]?\d{4}\b'
    ]
    
    for pattern in patterns:
        match = re.search(pattern, text)
        if match:
            return match.group(0)
    
    return None


def parse_resume(text: str, skills_db: Dict[str, str] = None) -> Dict:
    """
    Comprehensive resume parsing
    
    Args:
        text: Resume text
        skills_db: Skills database (uses default if None)
    
    Returns:
        Dictionary with parsed resume information
    """
    if skills_db is None:
        skills_db = SKILLS_DATABASE
    
    parsed = {
        "name": extract_name(text),
        "email": extract_email(text),
        "phone": extract_phone(text),
        "skills": extract_skills(text, skills_db),
        "years_experience": extract_years_experience(text),
        "education": extract_education(text),
    }
    
    return parsed


if __name__ == "__main__":
    # Test extraction
    sample_text = """
    John Doe
    john.doe@email.com | (555) 123-4567
    
    Experienced Python developer with 5+ years in machine learning and data science.
    Skills: Python, SQL, TensorFlow, PyTorch, scikit-learn, AWS
    
    Education: B.S. in Computer Science
    """
    
    result = parse_resume(sample_text)
    print("Parsed Resume:")
    for key, value in result.items():
        print(f"  {key}: {value}")
