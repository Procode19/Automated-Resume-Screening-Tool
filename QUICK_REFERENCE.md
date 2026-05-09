# Quick Reference Card

## 🚀 Quick Start (Copy-Paste Ready)

### Step 1: Navigate to Project
```bash
cd "c:\Users\Om Navgire\OneDrive\Desktop\Automated Resume\Automated-Resume-Screening-Tool"
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Run the System
```bash
python main.py
```

### Expected Result
✓ Processes 5 sample resumes  
✓ Generates ranking report  
✓ Shows scores and decisions  
✓ Creates CSV and JSON outputs  

---

## 📁 Key Files & Locations

| File | Location | Purpose |
|------|----------|---------|
| Main Script | `main.py` | Run this to execute pipeline |
| Configuration | `src/config.py` | Skills, weights, thresholds |
| Sample Resumes | `resumes/*.txt` | 5 test resumes |
| Job Description | `data/job_description.txt` | Position requirements |
| Reports (CSV) | `outputs/shortlist_report.csv` | Ranked candidates |
| Reports (JSON) | `outputs/detailed_report.json` | Detailed analysis |
| Documentation | `docs/README.md` | All guides here |

---

## 🎯 Expected Scores (Sample)

```
Alice Johnson    → 0.88  SHORTLIST ✓
Emma Davis       → 0.79  SHORTLIST ✓
Carol Williams   → 0.62  REJECT
Bob Smith        → 0.48  REJECT
David Brown      → 0.42  REJECT
```

---

## 📊 Scoring Formula

```
Score = 0.40 × Semantic_Similarity
      + 0.35 × Must_Have_Coverage
      + 0.15 × Experience_Score
      - 0.10 × Gap_Penalty

Shortlist Threshold: 0.65
```

---

## 🔧 Customize (5 minutes)

### Change Job Requirements
Edit `main.py` line 45:
```python
must_have_skills = ["sql", "python", "powerbi"]  # Modify this
nice_to_have_skills = ["aws", "docker"]           # And this
```

### Change Scoring Weights
Edit `src/config.py`:
```python
SCORE_WEIGHTS = {
    "semantic_similarity": 0.40,     # Change this
    "must_have_coverage": 0.35,
    "experience_years": 0.15,
    "gap_penalty": -0.10
}
```

### Add More Resumes
1. Add .txt files to `resumes/` folder
2. Run `python main.py`
3. Done! ✓

---

## 📝 Output Files Generated

After running `python main.py`:

### 1. Console Output
- Displayed in terminal
- Shows step-by-step progress
- Lists candidates with scores

### 2. shortlist_report.csv
```
Location: outputs/shortlist_report.csv
Format: Spreadsheet (open in Excel)
Contains: Rank, Name, Score, Decision, Skills
```

### 3. detailed_report.json
```
Location: outputs/detailed_report.json
Format: JSON structure
Contains: Full reasoning for each candidate
```

---

## 🐛 Common Issues & Fixes

| Issue | Solution |
|-------|----------|
| "ModuleNotFoundError" | `pip install -r requirements.txt` |
| No resumes found | Check `resumes/` folder has .txt files |
| Job description not found | Check `data/job_description.txt` exists |
| Permission denied | Run from project folder, use cd command |
| All candidates rejected | Adjust SHORTLIST_THRESHOLD in config.py |

---

## 📚 Documentation Map

```
📖 Start Here
├── README.md                    ← Main overview
├── docs/COMPLETE_GUIDE.md       ← Comprehensive guide
│
├── Technical Deep-Dive
├── docs/ARCHITECTURE.md         ← System design
├── docs/GITHUB_GUIDE.md         ← GitHub submission
│
├── Interview Ready
└── docs/INTERVIEW_PREP.md       ← 10 Q&A + tips
```

---

## 💻 Module Functions Quick Reference

```python
# Ingest Module
from src.ingest import read_resume_file, read_job_description

# Extract Module  
from src.extract import parse_resume

# Features Module
from src.features import create_features

# Rank Module
from src.rank import rank_candidates, calculate_score

# Report Module
from src.report import save_ranking_report_csv, print_shortlist_summary
```

---

## 📊 Sample Test Runs

### Test 1: Default (Data Analyst Role)
```bash
python main.py
# Should shortlist: Alice, Emma
# Should reject: Carol, Bob, David
```

### Test 2: Modify Job Description
Edit `data/job_description.txt`, run:
```bash
python main.py
# Results will change based on new requirements
```

### Test 3: Add Custom Resume
1. Create `resumes/resume_6_frank.txt`
2. Add resume content
3. Run `python main.py`
4. See Frank ranked alongside others

---

## 🎓 Learning Resources

### NLP Concepts Used
- Text preprocessing & regex
- Fuzzy string matching
- Keyword extraction
- Similarity metrics (Jaccard)

### ML Concepts Used
- Feature engineering
- Weighted scoring
- Classification (shortlist/reject)
- Explainability

### Python Skills Demonstrated
- File I/O (PDF, DOCX, TXT)
- Data structures (dict, list, set)
- String manipulation
- Regular expressions
- Function design

---

## 🚀 GitHub in 5 Steps

```bash
# Step 1: Initialize
git init

# Step 2: Add remote
git remote add origin https://github.com/yourusername/repo-name.git

# Step 3: Add files
git add .

# Step 4: Commit
git commit -m "Initial commit: Resume screening system"

# Step 5: Push
git push -u origin main
```

---

## 🎯 Interview Talking Points (30 seconds)

"I built an automated resume screening tool that processes resumes, extracts skills and experience, matches them against job requirements, scores candidates using a weighted algorithm, and generates a ranked shortlist. It combines NLP techniques like fuzzy matching and keyword extraction with a configurable scoring system. This project demonstrates my ability to build production-quality systems that solve real business problems."

---

## 📋 Pre-Submission Checklist

- [ ] Code runs: `python main.py` works
- [ ] Reports generated: CSV & JSON created
- [ ] Documentation: README is comprehensive
- [ ] GitHub ready: Code committed and pushed
- [ ] Tested: Ran with sample data successfully
- [ ] Customizable: Can modify skills/weights
- [ ] Documented: All code has comments
- [ ] Interview prep: Can explain everything

---

## 🏆 What You've Accomplished

✅ Full Python project  
✅ NLP pipeline  
✅ ML algorithm  
✅ Production code  
✅ Comprehensive docs  
✅ Portfolio piece  
✅ Interview ready  

---

## 💡 Quick Tips

1. **Run locally first** before pushing to GitHub
2. **Test with sample data** to verify everything works
3. **Customize requirements** to see how scores change
4. **Read the output** to understand what's happening
5. **Document your approach** for interviews
6. **Add screenshots** showing results for GitHub

---

## 🔗 Important Links

- **Main README**: [README.md](../README.md)
- **Complete Guide**: [COMPLETE_GUIDE.md](COMPLETE_GUIDE.md)
- **Architecture**: [ARCHITECTURE.md](ARCHITECTURE.md)
- **Interview Prep**: [INTERVIEW_PREP.md](INTERVIEW_PREP.md)
- **GitHub Guide**: [GITHUB_GUIDE.md](GITHUB_GUIDE.md)

---

## 📞 Troubleshooting Summary

**Won't run?**
→ Check: Python installed, requirements installed, correct directory

**All candidates rejected?**
→ Adjust: SHORTLIST_THRESHOLD in config.py (try 0.60)

**Scores too low?**
→ Check: Must-have skills match, increase semantic_similarity weight

**Need to customize?**
→ Edit: main.py (requirements) or config.py (weights/thresholds)

---

**Version:** 1.0.0  
**Print this page for quick reference!**

Good luck! 🚀
