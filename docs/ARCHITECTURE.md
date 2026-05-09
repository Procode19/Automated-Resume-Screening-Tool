# Architecture Documentation

## System Architecture

### High-Level Overview

```
┌──────────────────────────────────────────────────────────────┐
│                    Resume Screening System                    │
└──────────────────────────────────────────────────────────────┘
                              │
        ┌─────────────────────┼─────────────────────┐
        │                     │                     │
        ▼                     ▼                     ▼
   ┌─────────┐          ┌──────────┐         ┌──────────────┐
   │ Resumes │          │ Job Desc │         │ Skills DB    │
   │(PDF/TXT)│          │          │         │ Configuration│
   └────┬────┘          └─────┬────┘         └──────┬───────┘
        │                     │                     │
        ▼                     ▼                     ▼
   ┌─────────────────────────────────────────────────────────┐
   │              INGESTION & PREPROCESSING                   │
   │  - Text extraction, cleaning, normalization              │
   └──────────────────────┬──────────────────────────────────┘
                          │
   ┌──────────────────────▼──────────────────────┐
   │         ENTITY EXTRACTION                   │
   │  - Skills extraction                        │
   │  - Years of experience                      │
   │  - Education level                          │
   │  - Contact information                      │
   └──────────────────────┬──────────────────────┘
                          │
   ┌──────────────────────▼──────────────────────┐
   │         FEATURE ENGINEERING                 │
   │  - Must-have skill coverage                 │
   │  - Semantic similarity                      │
   │  - Experience scoring                       │
   │  - Gap penalty calculation                  │
   └──────────────────────┬──────────────────────┘
                          │
   ┌──────────────────────▼──────────────────────┐
   │      SCORING & RANKING                      │
   │  - Weighted score calculation               │
   │  - Shortlist/Reject decision                │
   │  - Reasoning generation                     │
   └──────────────────────┬──────────────────────┘
                          │
        ┌─────────────────┼──────────────────┐
        ▼                 ▼                  ▼
    ┌────────┐      ┌──────────┐      ┌──────────┐
    │ CSV    │      │ JSON     │      │ Console  │
    │Report  │      │ Report   │      │ Summary  │
    └────────┘      └──────────┘      └──────────┘
```

## Module Architecture

### 1. Ingest Module (`ingest.py`)
**Responsibility:** File reading and text extraction

```
Input: File paths (PDF, DOCX, TXT)
    │
    ├─► PDF Processing
    │   └─ pdfplumber extraction
    │
    ├─► DOCX Processing
    │   └─ python-docx paragraph extraction
    │
    └─► TXT Processing
        └─ Direct file reading

Output: Clean normalized text
```

**Key Functions:**
- `read_resume_file()` - Unified file reader
- `clean_text()` - Text normalization
- `read_job_description()` - JD reader
- `extract_must_haves_from_jd()` - Requirement extraction

---

### 2. Extract Module (`extract.py`)
**Responsibility:** Entity and skill recognition

```
Input: Raw resume text
    │
    ├─► Skill Extraction
    │   ├─ Exact matching against skills DB
    │   ├─ Fuzzy matching (80%+ similarity)
    │   └─ Duplicate removal
    │
    ├─► Experience Extraction
    │   ├─ Regex pattern matching
    │   └─ Duration calculation
    │
    ├─► Education Extraction
    │   ├─ Education level mapping
    │   └─ Degree type identification
    │
    └─► Contact Extraction
        ├─ Email extraction
        ├─ Phone extraction
        └─ Name extraction

Output: Parsed resume dictionary
```

**Key Functions:**
- `extract_skills()` - Skill recognition with fuzzy matching
- `extract_years_experience()` - Experience duration
- `extract_education()` - Education level
- `parse_resume()` - Unified parser

---

### 3. Features Module (`features.py`)
**Responsibility:** Feature creation for matching

```
Input: Parsed resume + Job description
    │
    ├─► Must-Have Coverage
    │   ├─ Count matching must-haves
    │   ├─ Calculate coverage percentage
    │   └─ Identify missing skills
    │
    ├─► Nice-to-Have Coverage
    │   ├─ Count matching nice-to-haves
    │   └─ Calculate coverage percentage
    │
    ├─► Semantic Similarity
    │   ├─ Extract keywords from both
    │   ├─ Calculate Jaccard similarity
    │   └─ Normalize to 0-1 range
    │
    ├─► Experience Scoring
    │   ├─ Calculate years ratio
    │   ├─ Normalize to requirement
    │   └─ Cap at 1.0
    │
    └─► Gap Penalty
        └─ Penalize for missing must-haves

Output: Feature dictionary
```

**Key Functions:**
- `calculate_must_have_coverage()` - Required skill matching
- `calculate_semantic_similarity()` - Text similarity
- `create_features()` - Unified feature creation

---

### 4. Rank Module (`rank.py`)
**Responsibility:** Scoring and ranking logic

```
Input: Features for all candidates
    │
    ├─► Score Calculation
    │   ├─ Semantic similarity weight: 0.40
    │   ├─ Must-have coverage weight: 0.35
    │   ├─ Experience weight: 0.15
    │   └─ Gap penalty weight: -0.10
    │
    ├─► Shortlist Decision
    │   ├─ If score >= 0.65: SHORTLIST
    │   └─ If score < 0.65: REJECT
    │
    └─► Reason Generation
        ├─ Key strengths identification
        ├─ Concern flagging
        └─ Human-readable explanation

Output: Ranked candidate list
```

**Score Formula:**
```
Score = 0.40 × Semantic_Sim 
       + 0.35 × (Must_Hits / Must_Total)
       + 0.15 × min(1.0, Exp_Years / Min_Req)
       - 0.10 × Gap_Penalty
```

**Key Functions:**
- `calculate_score()` - Composite scoring
- `rank_candidates()` - Sorting and ranking
- `generate_reasons()` - Decision explanation

---

### 5. Report Module (`report.py`)
**Responsibility:** Report generation and export

```
Input: Ranked candidates
    │
    ├─► CSV Report
    │   └─ Spreadsheet-friendly format
    │
    ├─► JSON Report
    │   └─ Detailed structured format
    │
    └─► Console Summary
        └─ Human-readable terminal output

Output: Files + Console output
```

**Key Functions:**
- `save_ranking_report_csv()` - CSV export
- `save_detailed_report_json()` - JSON export
- `print_shortlist_summary()` - Console output
- `generate_skill_gap_analysis()` - Gap analysis

---

## Data Flow

### Example: Processing One Resume

```
1. INPUT
   ├─ File: "resume_alice.txt"
   └─ Job Description: "Senior Data Analyst..."

2. INGESTION
   ├─ Read file → "Alice Johnson... 4+ years... Python SQL..."
   └─ Clean text → "alice johnson 4 years python sql"

3. EXTRACTION
   ├─ Skills: ["Python", "SQL", "Power BI", "Excel", "Azure"]
   ├─ Experience: 4.0
   ├─ Education: "B.S"
   └─ Email: "alice.johnson@email.com"

4. FEATURE ENGINEERING
   ├─ Must-have ["SQL", "Power BI", "Excel", "Python"]
   ├─ Coverage: 3/4 = 0.75 (missing AWS)
   ├─ Semantic match: 0.78
   ├─ Experience score: 0.8 (4 years / 5 min)
   └─ Gap penalty: -0.05

5. SCORING
   ├─ Score = 0.40×0.78 + 0.35×0.75 + 0.15×0.8 - 0.10×0.05
   ├─ Score = 0.312 + 0.263 + 0.12 - 0.005 = 0.690
   └─ Decision: SHORTLIST (0.690 > 0.65)

6. REASONING
   ├─ Status: "Shortlisted"
   ├─ Strengths: ["Strong match on skills", "Meets experience"]
   ├─ Concerns: ["Missing AWS for nice-to-haves"]
   └─ Must-have: "3/4"

7. OUTPUT
   ├─ Ranked position: #1
   └─ Report entry created
```

---

## Configuration System

### `config.py` Architecture

```python
SKILLS_DATABASE          # 65+ technical skills
    ├─ Programming languages
    ├─ Data & Analytics
    ├─ Cloud platforms
    ├─ Web frameworks
    └─ DevOps & Tools

SCORE_WEIGHTS            # Configurable weights
    ├─ semantic_similarity: 0.40
    ├─ must_have_coverage: 0.35
    ├─ experience_years: 0.15
    └─ gap_penalty: -0.10

THRESHOLDS
    ├─ SHORTLIST_THRESHOLD: 0.65
    ├─ REJECT_THRESHOLD: 0.40
    └─ SKILL_MATCH_THRESHOLD: 85%

EDUCATION_LEVELS         # Education mapping
    ├─ PhD: 5
    ├─ Masters: 4
    ├─ Bachelors: 3
    └─ Associate: 2
```

---

## Similarity Metrics

### 1. Skill Matching (Exact + Fuzzy)
```
Input: Resume text, Skills database
Process:
  1. Tokenize text into words
  2. For each skill in database:
     a. Check exact match in text (highest priority)
     b. If not found, check fuzzy match with 80%+ threshold
     c. Use SequenceMatcher for similarity calculation
Output: List of matched skills
```

### 2. Semantic Similarity (Keyword Overlap)
```
Input: Resume text, Job description
Process:
  1. Extract keywords from both (remove stop words)
  2. Create sets of keywords
  3. Calculate Jaccard similarity: |intersection| / |union|
Formula:
  Similarity = |Resume_Keywords ∩ JD_Keywords| / 
               |Resume_Keywords ∪ JD_Keywords|
Output: Similarity score (0-1)
```

### 3. Must-Have Coverage
```
Input: Candidate skills, Must-have requirements
Process:
  1. Count skills matching must-have requirements
  2. Divide by total must-have count
Formula:
  Coverage = Matched_Skills / Total_Must_Have_Skills
Output: Coverage percentage (0-1)
```

---

## Scoring Algorithm Explained

### Why This Weighting?

| Component | Weight | Reason |
|-----------|--------|--------|
| Semantic Similarity | 40% | Indicates overall fit |
| Must-Have Coverage | 35% | Critical requirements |
| Experience | 15% | Minimum threshold validation |
| Gap Penalty | -10% | Penalize missing requirements |

### Score Interpretation

```
0.85-1.00 ⭐⭐⭐⭐⭐ Excellent - Highly Recommended
0.70-0.84 ⭐⭐⭐⭐  Good - Consider for interview
0.65-0.69 ⭐⭐⭐   Fair - Shortlist if needed
0.50-0.64 ⭐⭐    Poor - Marginal candidate
0.00-0.49 ⭐     Very Poor - Reject
```

---

## Error Handling

### Ingest Module
```
PDF Parsing Error
  ├─ Fallback: Try text extraction
  └─ Fail: Skip file, log error

DOCX Parsing Error
  ├─ Fallback: None
  └─ Fail: Skip file, log error

Encoding Error
  └─ Use: UTF-8 with error='ignore'
```

### Extract Module
```
No Years Found
  ├─ Default: None/0.0
  └─ Impact: Reduced experience score

No Education Found
  ├─ Default: None
  └─ Impact: No penalty

No Skills Found
  ├─ Default: []
  └─ Impact: Low must-have coverage
```

---

## Performance Considerations

### Time Complexity
- Text extraction: O(n) - linear with file size
- Skill extraction: O(m×k) - m words, k skills in DB
- Similarity: O(n+m) - keyword extraction
- **Overall:** O(n + m×k) per resume

### Space Complexity
- Resumes stored in memory: O(n)
- Skills database: O(k)
- Features: O(c) - constant per candidate
- **Overall:** O(n + k)

### Optimization Opportunities
1. Cache skills database
2. Precompile regex patterns
3. Batch processing for multiple resumes
4. Parallel processing with multiprocessing

---

## Extensibility Points

### 1. Custom Skills Database
```python
# In config.py
CUSTOM_SKILLS = {
    "your_skill": "Display Name",
    ...
}
```

### 2. Custom Scoring Weights
```python
custom_weights = {
    "semantic_similarity": 0.50,
    "must_have_coverage": 0.30,
    "experience_years": 0.10,
    "gap_penalty": -0.10
}
score = calculate_score(features, custom_weights)
```

### 3. Custom Thresholds
```python
CUSTOM_SHORTLIST_THRESHOLD = 0.70
CUSTOM_REJECT_THRESHOLD = 0.30
```

### 4. Add New Extractors
```python
def extract_certifications(text: str) -> List[str]:
    # Custom implementation
    pass

# Add to parse_resume()
parsed["certifications"] = extract_certifications(text)
```

---

## Future Architecture Improvements

### Phase 2: ML-Based Similarity
```
Current: Keyword overlap
Future: Sentence Transformers (BERT embeddings)
  - Better semantic understanding
  - Handles synonyms naturally
  - Learns context-specific meaning
```

### Phase 3: Database Integration
```
Current: In-memory processing
Future: SQLite/PostgreSQL
  - Persistent storage
  - Query optimization
  - Audit trails
  - Version history
```

### Phase 4: FastAPI Backend
```
Current: CLI only
Future: REST API
  - /resume/upload
  - /job/create
  - /rank/{job_id}
  - /results/{job_id}
```

### Phase 5: Advanced NLP
```
Current: Regex-based
Future: spaCy NER
  - Named entity recognition
  - Dependency parsing
  - Company extraction
  - Title identification
```

---

## Testing Strategy

### Unit Tests
```python
test_extract_skills()          # Skills extraction
test_extract_years()           # Year calculation
test_calculate_score()         # Scoring logic
test_similarity()              # Similarity metric
```

### Integration Tests
```python
test_full_pipeline()           # End-to-end
test_ranking_order()           # Ranking correctness
test_report_generation()       # Report creation
```

### Data Quality Tests
```python
test_resume_parsing()          # All fields extracted
test_no_null_scores()          # All candidates scored
test_ranking_consistency()     # Deterministic output
```

---

## Documentation Guides

- [Setup Guide](SETUP_GUIDE.md) - Installation & configuration
- [API Reference](API_REFERENCE.md) - Function documentation
- [Interview Prep](../docs/INTERVIEW_PREP.md) - Interview Q&A
- [Deployment Guide](../docs/DEPLOYMENT.md) - Production setup

---

**Version:** 1.0.0  
**Last Updated:** May 8, 2024
