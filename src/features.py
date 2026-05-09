"""
Feature Engineering Module
Creates features for matching resumes with job descriptions
"""

from typing import Dict, List
from src.config import SKILLS_DATABASE
import re


def calculate_must_have_coverage(candidate_skills: List[str], must_have_skills: List[str]) -> Dict:
    """
    Calculate coverage of must-have skills
    
    Args:
        candidate_skills: Skills extracted from resume
        must_have_skills: Required skills from job description
    
    Returns:
        Dictionary with coverage information
    """
    candidate_skills_lower = [s.lower() for s in candidate_skills]
    must_have_lower = [s.lower() for s in must_have_skills]
    
    hits = sum(1 for skill in must_have_lower if skill in candidate_skills_lower)
    total = len(must_have_lower) if must_have_lower else 1
    coverage = hits / total
    
    missing_skills = [skill for skill in must_have_lower if skill not in candidate_skills_lower]
    
    return {
        "hits": hits,
        "total": total,
        "coverage": coverage,
        "missing_skills": missing_skills
    }


def extract_text_keywords(text: str) -> List[str]:
    """
    Extract keywords from text for semantic matching
    
    Args:
        text: Text to extract keywords from
    
    Returns:
        List of keywords
    """
    # Remove common stop words
    stop_words = {
        'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 
        'of', 'with', 'by', 'from', 'is', 'was', 'are', 'be', 'have', 'has',
        'had', 'do', 'does', 'did', 'will', 'would', 'could', 'should', 'may',
        'might', 'can', 'as', 'if', 'than', 'this', 'that', 'these', 'those'
    }
    
    words = re.findall(r'\b[a-z]+\b', text.lower())
    keywords = [w for w in words if w not in stop_words and len(w) > 3]
    
    return list(set(keywords))  # Unique keywords


def calculate_semantic_similarity(resume_text: str, jd_text: str) -> float:
    """
    Calculate semantic similarity between resume and job description
    Uses simple TF-IDF-like approach with keyword overlap
    
    Args:
        resume_text: Resume text
        jd_text: Job description text
    
    Returns:
        Similarity score (0-1)
    """
    resume_keywords = set(extract_text_keywords(resume_text))
    jd_keywords = set(extract_text_keywords(jd_text))
    
    if not jd_keywords:
        return 0.0
    
    # Jaccard similarity
    intersection = len(resume_keywords & jd_keywords)
    union = len(resume_keywords | jd_keywords)
    
    if union == 0:
        return 0.0
    
    similarity = intersection / union
    return min(similarity, 1.0)


def extract_nice_to_have_skills(candidate_skills: List[str], nice_to_have: List[str]) -> Dict:
    """
    Calculate coverage of nice-to-have skills
    
    Args:
        candidate_skills: Skills from resume
        nice_to_have: Nice-to-have skills from job
    
    Returns:
        Coverage information
    """
    candidate_lower = [s.lower() for s in candidate_skills]
    nice_lower = [s.lower() for s in nice_to_have]
    
    hits = sum(1 for skill in nice_lower if skill in candidate_lower)
    total = len(nice_lower) if nice_lower else 1
    
    return {
        "hits": hits,
        "total": total,
        "coverage": hits / total if total > 0 else 0
    }


def create_features(
    resume_parsed: Dict,
    jd_text: str,
    resume_raw_text: str,
    must_have_skills: List[str],
    nice_to_have_skills: List[str] = None,
    min_required_years: float = 0.0
) -> Dict:
    """
    Create comprehensive feature set for matching
    
    Args:
        resume_parsed: Parsed resume dictionary
        jd_text: Job description text
        resume_raw_text: Raw resume text
        must_have_skills: Required skills
        nice_to_have_skills: Nice-to-have skills
        min_required_years: Minimum required experience
    
    Returns:
        Feature dictionary
    """
    if nice_to_have_skills is None:
        nice_to_have_skills = []
    
    must_have_coverage = calculate_must_have_coverage(
        resume_parsed.get("skills", []),
        must_have_skills
    )
    
    nice_to_have_coverage = extract_nice_to_have_skills(
        resume_parsed.get("skills", []),
        nice_to_have_skills
    )
    
    years_exp = resume_parsed.get("years_experience") or 0.0
    experience_score = min(years_exp / max(min_required_years, 1.0), 1.0)
    
    semantic_sim = calculate_semantic_similarity(resume_raw_text, jd_text)
    
    # Gap penalty: missing must-have skills
    gap_penalty = 0.1 * must_have_coverage["total"] - (0.1 * must_have_coverage["hits"])
    
    return {
        "must_have_coverage": must_have_coverage,
        "nice_to_have_coverage": nice_to_have_coverage,
        "semantic_similarity": semantic_sim,
        "experience_score": experience_score,
        "years_experience": years_exp,
        "education": resume_parsed.get("education"),
        "gap_penalty": gap_penalty,
        "candidate_skills": resume_parsed.get("skills", [])
    }


if __name__ == "__main__":
    # Test features
    test_resume = {
        "skills": ["Python", "SQL", "Power BI", "Excel"],
        "years_experience": 3.5,
        "education": "B.S"
    }
    
    test_jd = "Senior Data Analyst with SQL, Power BI, Excel skills"
    test_resume_text = "Data analyst with 3.5 years Python SQL Power BI"
    must_haves = ["sql", "power bi", "excel"]
    
    features = create_features(test_resume, test_jd, test_resume_text, must_haves)
    print("Generated Features:")
    for key, value in features.items():
        print(f"  {key}: {value}")
