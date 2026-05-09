#!/usr/bin/env python3
"""
Automated Resume Screening Tool - Main Script
Complete pipeline for resume screening and candidate ranking
"""

import os
import sys
from pathlib import Path

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent))

from src.ingest import read_resume_file, read_job_description, extract_must_haves_from_jd
from src.extract import parse_resume
from src.features import create_features
from src.rank import rank_candidates, generate_shortlist_report, identify_skill_gaps
from src.report import (
    save_ranking_report_csv,
    save_detailed_report_json,
    print_shortlist_summary,
    generate_skill_gap_analysis
)
from src.config import SKILLS_DATABASE


def main():
    """
    Main screening pipeline
    """
    print("\n" + "="*80)
    print("AUTOMATED RESUME SCREENING TOOL")
    print("="*80 + "\n")
    
    # Step 1: Read job description
    print("[Step 1] Loading Job Description...")
    job_description_path = "data/job_description.txt"
    
    if not os.path.exists(job_description_path):
        print(f"  ❌ Job description not found: {job_description_path}")
        return
    
    jd_text = read_job_description(job_description_path)
    print(f"  ✓ Loaded job description ({len(jd_text)} characters)")
    
    # Step 2: Extract must-have and nice-to-have skills from JD
    print("\n[Step 2] Extracting Required Skills from Job Description...")
    must_have_skills = ["sql", "power bi", "excel", "python"]  # Explicitly set
    nice_to_have_skills = ["aws", "tableau", "git"]
    
    print(f"  ✓ Must-have skills: {', '.join(must_have_skills)}")
    print(f"  ✓ Nice-to-have skills: {', '.join(nice_to_have_skills)}")
    
    # Step 3: Process resumes
    print("\n[Step 3] Processing Resumes...")
    
    resumes_dir = Path("resumes")
    if not resumes_dir.exists():
        print(f"  ❌ Resumes directory not found: {resumes_dir}")
        return
    
    resume_files = sorted(resumes_dir.glob("*.txt"))
    print(f"  Found {len(resume_files)} resume files")
    
    candidates = []
    features_list = []
    
    for idx, resume_file in enumerate(resume_files, 1):
        candidate_name = resume_file.stem.replace("resume_", "").replace("_", " ").title()
        print(f"\n  [{idx}] Processing: {candidate_name}")
        
        try:
            # Read resume
            resume_text = read_resume_file(str(resume_file))
            
            # Parse resume
            parsed = parse_resume(resume_text, SKILLS_DATABASE)
            
            # Create features
            features = create_features(
                parsed,
                jd_text,
                resume_text,
                must_have_skills,
                nice_to_have_skills,
                min_required_years=3.0
            )
            
            # Store candidate info
            candidate = {
                "id": f"C{idx:03d}",
                "name": parsed.get("name") or candidate_name,
                "email": parsed.get("email"),
                "phone": parsed.get("phone"),
                "file": resume_file.name
            }
            
            candidates.append(candidate)
            features_list.append(features)
            
            print(f"      ✓ Extracted skills: {', '.join(parsed.get('skills', [])[:5])}")
            print(f"      ✓ Years of experience: {parsed.get('years_experience', 'N/A')}")
            print(f"      ✓ Education: {parsed.get('education', 'N/A')}")
            
        except Exception as e:
            print(f"      ❌ Error: {str(e)}")
    
    if not candidates:
        print("\n❌ No resumes were successfully processed.")
        return
    
    # Step 4: Rank candidates
    print("\n[Step 4] Ranking Candidates...")
    ranked_candidates = rank_candidates(candidates, features_list)
    print(f"  ✓ Ranked {len(ranked_candidates)} candidates")
    
    # Step 5: Generate reports
    print("\n[Step 5] Generating Reports...")
    
    # Console summary
    print_shortlist_summary(ranked_candidates, "Data Analyst Position")
    
    # CSV report
    csv_path = save_ranking_report_csv(ranked_candidates)
    print(f"  ✓ Saved CSV report: {csv_path}")
    
    # JSON report
    json_path = save_detailed_report_json(ranked_candidates, "Data Analyst")
    print(f"  ✓ Saved detailed report: {json_path}")
    
    # Skill gap analysis
    print("\n[Step 6] Skill Gap Analysis...")
    gap_analysis = generate_skill_gap_analysis(ranked_candidates, must_have_skills)
    print(gap_analysis)
    
    # Step 7: Summary statistics
    print("\n[Step 7] Summary Statistics")
    print("-" * 50)
    
    shortlisted = [c for c in ranked_candidates if c['shortlist']]
    rejected = [c for c in ranked_candidates if not c['shortlist']]
    
    print(f"Total Candidates: {len(ranked_candidates)}")
    print(f"Shortlisted: {len(shortlisted)} ({len(shortlisted)/len(ranked_candidates):.1%})")
    print(f"Rejected: {len(rejected)} ({len(rejected)/len(ranked_candidates):.1%})")
    
    if ranked_candidates:
        scores = [c['score'] for c in ranked_candidates]
        print(f"Average Score: {sum(scores)/len(scores):.3f}")
        print(f"Highest Score: {max(scores):.3f}")
        print(f"Lowest Score: {min(scores):.3f}")
    
    print("\n✓ Screening complete!")
    print("\n" + "="*80 + "\n")


if __name__ == "__main__":
    main()
