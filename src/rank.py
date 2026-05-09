"""
Resume Ranking and Scoring Module
Calculates scores and ranks candidates
"""

from typing import Dict, List, Tuple
from src.config import SCORE_WEIGHTS, SHORTLIST_THRESHOLD, REJECT_THRESHOLD


def calculate_score(features: Dict, weights: Dict = None) -> float:
    """
    Calculate comprehensive score for a resume
    
    Args:
        features: Feature dictionary from feature engineering
        weights: Custom weights for scoring components
    
    Returns:
        Final score (0-1)
    """
    if weights is None:
        weights = SCORE_WEIGHTS
    
    # Normalize features
    must_have_cov = features["must_have_coverage"]["coverage"]
    semantic_sim = features["semantic_similarity"]
    exp_score = features["experience_score"]
    gap_penalty = features["gap_penalty"]
    
    # Weighted score
    score = (
        weights["semantic_similarity"] * semantic_sim +
        weights["must_have_coverage"] * must_have_cov +
        weights["experience_years"] * exp_score +
        weights["gap_penalty"] * gap_penalty
    )
    
    # Clamp score between 0 and 1
    score = max(0.0, min(1.0, score))
    
    return score


def generate_reasons(
    features: Dict,
    candidate_name: str = "Candidate",
    shortlist: bool = True
) -> Dict:
    """
    Generate human-readable reasons for the score
    
    Args:
        features: Feature dictionary
        candidate_name: Candidate's name
        shortlist: Whether candidate is shortlisted
    
    Returns:
        Dictionary with explanation
    """
    reasons = {
        "name": candidate_name,
        "status": "Shortlisted" if shortlist else "Not Shortlisted",
        "must_have_skills_matched": f"{features['must_have_coverage']['hits']}/{features['must_have_coverage']['total']}",
        "missing_skills": features["must_have_coverage"]["missing_skills"],
        "nice_to_have_matched": f"{features['nice_to_have_coverage']['hits']}/{features['nice_to_have_coverage']['total']}",
        "semantic_match": f"{features['semantic_similarity']:.1%}",
        "years_experience": features["years_experience"],
        "education": features["education"],
        "key_strengths": [],
        "concerns": []
    }
    
    # Identify strengths
    if features["must_have_coverage"]["coverage"] >= 0.8:
        reasons["key_strengths"].append("Strong match on required skills")
    
    if features["experience_score"] >= 0.8:
        reasons["key_strengths"].append("Meets or exceeds experience requirement")
    
    if features["nice_to_have_coverage"]["coverage"] >= 0.5:
        reasons["key_strengths"].append("Good match on nice-to-have skills")
    
    # Identify concerns
    if features["must_have_coverage"]["coverage"] < 0.6:
        reasons["concerns"].append("Missing several required skills")
    
    if features["experience_score"] < 0.5:
        reasons["concerns"].append("Experience below requirement")
    
    if features["gap_penalty"] > 0.2:
        reasons["concerns"].append("Notable skill gaps")
    
    return reasons


def rank_candidates(
    candidates: List[Dict],
    features_list: List[Dict]
) -> List[Dict]:
    """
    Rank candidates based on scores
    
    Args:
        candidates: List of candidate dictionaries
        features_list: List of corresponding feature dictionaries
    
    Returns:
        Ranked list of candidates with scores and reasons
    """
    ranked = []
    
    for candidate, features in zip(candidates, features_list):
        score = calculate_score(features)
        shortlist = score >= SHORTLIST_THRESHOLD
        
        reasons = generate_reasons(
            features,
            candidate.get("name", "Unknown"),
            shortlist
        )
        
        ranked.append({
            "candidate_id": candidate.get("id", "Unknown"),
            "name": candidate.get("name", "Unknown"),
            "score": score,
            "shortlist": shortlist,
            "reasons": reasons,
            "features": features
        })
    
    # Sort by score descending
    ranked.sort(key=lambda x: x["score"], reverse=True)
    
    return ranked


def generate_shortlist_report(
    ranked_candidates: List[Dict],
    job_title: str = "Position"
) -> Dict:
    """
    Generate shortlist report
    
    Args:
        ranked_candidates: Ranked candidates list
        job_title: Job title for the report
    
    Returns:
        Report dictionary
    """
    shortlisted = [c for c in ranked_candidates if c["shortlist"]]
    rejected = [c for c in ranked_candidates if not c["shortlist"]]
    
    report = {
        "job_title": job_title,
        "total_candidates": len(ranked_candidates),
        "shortlisted_count": len(shortlisted),
        "rejected_count": len(rejected),
        "shortlist_rate": len(shortlisted) / len(ranked_candidates) if ranked_candidates else 0,
        "top_candidates": shortlisted[:5],
        "average_score": sum(c["score"] for c in ranked_candidates) / len(ranked_candidates) if ranked_candidates else 0,
        "all_candidates": ranked_candidates
    }
    
    return report


def identify_skill_gaps(ranked_candidates: List[Dict]) -> Dict:
    """
    Identify overall skill gaps across shortlisted candidates
    
    Args:
        ranked_candidates: Ranked candidates list
    
    Returns:
        Skill gap analysis
    """
    shortlisted = [c for c in ranked_candidates if c["shortlist"]]
    
    all_missing_skills = []
    skill_gap_frequency = {}
    
    for candidate in shortlisted:
        missing = candidate["reasons"]["missing_skills"]
        all_missing_skills.extend(missing)
    
    for skill in all_missing_skills:
        skill_gap_frequency[skill] = skill_gap_frequency.get(skill, 0) + 1
    
    # Sort by frequency
    sorted_gaps = sorted(skill_gap_frequency.items(), key=lambda x: x[1], reverse=True)
    
    return {
        "total_shortlisted": len(shortlisted),
        "skill_gaps": sorted_gaps,
        "recommendation": (
            "Consider retraining or hiring for these skills"
            if sorted_gaps else "No critical skill gaps identified"
        )
    }


if __name__ == "__main__":
    # Test ranking
    test_features_1 = {
        "must_have_coverage": {"hits": 3, "total": 4, "coverage": 0.75, "missing_skills": ["AWS"]},
        "nice_to_have_coverage": {"hits": 1, "total": 2, "coverage": 0.5},
        "semantic_similarity": 0.72,
        "experience_score": 0.8,
        "years_experience": 4.0,
        "education": "B.S",
        "gap_penalty": 0.05,
        "candidate_skills": ["Python", "SQL", "Power BI"]
    }
    
    candidates = [{"id": "C001", "name": "Alice"}]
    
    ranked = rank_candidates(candidates, [test_features_1])
    print("Ranking Result:")
    for r in ranked:
        print(f"  {r['name']}: {r['score']:.3f} - {'SHORTLIST' if r['shortlist'] else 'REJECT'}")
