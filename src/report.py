"""
Report Generation Module
Creates comprehensive reports from screening results
"""

import csv
from typing import Dict, List
from datetime import datetime
import json
import os


def save_ranking_report_csv(
    ranked_candidates: List[Dict],
    output_path: str = "outputs/shortlist_report.csv"
) -> str:
    """
    Save ranking report to CSV file
    
    Args:
        ranked_candidates: Ranked candidates list
        output_path: Output file path
    
    Returns:
        Path to created file
    """
    # Create output directory if it doesn't exist
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    with open(output_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        
        # Header
        writer.writerow([
            'Rank',
            'Candidate Name',
            'Score',
            'Decision',
            'Must-Have Skills Match',
            'Missing Skills',
            'Experience (years)',
            'Semantic Match',
            'Education'
        ])
        
        # Data rows
        for idx, candidate in enumerate(ranked_candidates, 1):
            reasons = candidate['reasons']
            writer.writerow([
                idx,
                candidate['name'],
                f"{candidate['score']:.3f}",
                reasons['status'],
                reasons['must_have_skills_matched'],
                '; '.join(reasons['missing_skills']) if reasons['missing_skills'] else 'None',
                candidate['features']['years_experience'] or 'N/A',
                reasons['semantic_match'],
                reasons['education'] or 'N/A'
            ])
    
    return output_path


def save_detailed_report_json(
    ranked_candidates: List[Dict],
    job_title: str,
    output_path: str = "outputs/detailed_report.json"
) -> str:
    """
    Save detailed report in JSON format
    
    Args:
        ranked_candidates: Ranked candidates list
        job_title: Job title
        output_path: Output file path
    
    Returns:
        Path to created file
    """
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    report = {
        "metadata": {
            "generated_at": datetime.now().isoformat(),
            "job_title": job_title,
            "total_candidates": len(ranked_candidates),
            "shortlisted": sum(1 for c in ranked_candidates if c['shortlist']),
            "rejected": sum(1 for c in ranked_candidates if not c['shortlist'])
        },
        "candidates": []
    }
    
    for candidate in ranked_candidates:
        candidate_report = {
            "name": candidate['name'],
            "candidate_id": candidate['candidate_id'],
            "score": round(candidate['score'], 3),
            "decision": candidate['reasons']['status'],
            "reasoning": {
                "must_have_skills": candidate['reasons']['must_have_skills_matched'],
                "missing_skills": candidate['reasons']['missing_skills'],
                "nice_to_have_skills": candidate['reasons']['nice_to_have_matched'],
                "semantic_match": candidate['reasons']['semantic_match'],
                "experience": candidate['reasons']['years_experience'],
                "education": candidate['reasons']['education']
            },
            "strengths": candidate['reasons']['key_strengths'],
            "concerns": candidate['reasons']['concerns'],
            "extracted_skills": candidate['features']['candidate_skills']
        }
        report['candidates'].append(candidate_report)
    
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(report, f, indent=2)
    
    return output_path


def print_shortlist_summary(ranked_candidates: List[Dict], job_title: str = "Position"):
    """
    Print formatted shortlist summary to console
    
    Args:
        ranked_candidates: Ranked candidates list
        job_title: Job title
    """
    shortlisted = [c for c in ranked_candidates if c['shortlist']]
    rejected = [c for c in ranked_candidates if not c['shortlist']]
    
    print("\n" + "="*80)
    print(f"RESUME SCREENING REPORT - {job_title}")
    print("="*80)
    print(f"\nTotal Candidates Processed: {len(ranked_candidates)}")
    print(f"Shortlisted: {len(shortlisted)}")
    print(f"Rejected: {len(rejected)}")
    print(f"Shortlist Rate: {len(shortlisted)/len(ranked_candidates):.1%}" if ranked_candidates else "N/A")
    
    if ranked_candidates:
        avg_score = sum(c['score'] for c in ranked_candidates) / len(ranked_candidates)
        print(f"Average Score: {avg_score:.3f}")
    
    print("\n" + "-"*80)
    print("TOP CANDIDATES (SHORTLISTED)")
    print("-"*80)
    
    for idx, candidate in enumerate(shortlisted[:5], 1):
        print(f"\n#{idx} - {candidate['name']}")
        print(f"  Score: {candidate['score']:.3f}")
        reasons = candidate['reasons']
        print(f"  Must-Have Match: {reasons['must_have_skills_matched']}")
        print(f"  Semantic Match: {reasons['semantic_match']}")
        print(f"  Experience: {reasons['years_experience']} years")
        if reasons['missing_skills']:
            print(f"  Missing Skills: {', '.join(reasons['missing_skills'])}")
        print(f"  Strengths: {', '.join(reasons['key_strengths']) if reasons['key_strengths'] else 'N/A'}")
    
    if rejected:
        print("\n" + "-"*80)
        print(f"REJECTED CANDIDATES (Top 3)")
        print("-"*80)
        for idx, candidate in enumerate(rejected[:3], 1):
            print(f"\n- {candidate['name']} (Score: {candidate['score']:.3f})")
            reasons = candidate['reasons']
            print(f"  Concerns: {', '.join(reasons['concerns']) if reasons['concerns'] else 'Low overall match'}")
    
    print("\n" + "="*80 + "\n")


def generate_skill_gap_analysis(ranked_candidates: List[Dict], must_have_skills: List[str]) -> str:
    """
    Generate skill gap analysis report
    
    Args:
        ranked_candidates: Ranked candidates list
        must_have_skills: List of required skills
    
    Returns:
        Formatted skill gap analysis
    """
    shortlisted = [c for c in ranked_candidates if c['shortlist']]
    
    skill_coverage = {skill: 0 for skill in must_have_skills}
    
    for candidate in shortlisted:
        candidate_skills = [s.lower() for s in candidate['features']['candidate_skills']]
        for skill in must_have_skills:
            if skill.lower() in candidate_skills:
                skill_coverage[skill] += 1
    
    total_shortlisted = len(shortlisted) if shortlisted else 1
    
    analysis = "\nSKILL GAP ANALYSIS (Among Shortlisted Candidates)\n"
    analysis += "-" * 50 + "\n"
    
    for skill, count in sorted(skill_coverage.items(), key=lambda x: x[1], reverse=True):
        percentage = (count / total_shortlisted) * 100
        bar = "█" * int(percentage / 10) + "░" * (10 - int(percentage / 10))
        analysis += f"{skill:20s} [{bar}] {percentage:5.1f}% ({count}/{total_shortlisted})\n"
    
    return analysis


if __name__ == "__main__":
    # Test report generation
    test_candidates = [
        {
            "name": "Alice",
            "candidate_id": "C001",
            "score": 0.85,
            "shortlist": True,
            "reasons": {
                "status": "Shortlisted",
                "must_have_skills_matched": "3/4",
                "missing_skills": ["AWS"],
                "nice_to_have_matched": "2/3",
                "semantic_match": "85%",
                "years_experience": 4.0,
                "education": "B.S",
                "key_strengths": ["Strong match"],
                "concerns": []
            },
            "features": {"candidate_skills": ["Python", "SQL", "Power BI"]}
        }
    ]
    
    print_shortlist_summary(test_candidates, "Data Analyst")
