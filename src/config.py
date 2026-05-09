"""
Configuration and Skills Database
This module contains all configuration settings and the skills dictionary
"""

# Skills Database - Curated list of technical and professional skills
SKILLS_DATABASE = {
    # Programming Languages
    "python": "Python",
    "java": "Java",
    "javascript": "JavaScript",
    "c": "C",
    "cpp": "C++",
    "csharp": "C#",
    "go": "Go",
    "rust": "Rust",
    "php": "PHP",
    "ruby": "Ruby",
    
    # Data & Analytics
    "sql": "SQL",
    "nosql": "NoSQL",
    "mongodb": "MongoDB",
    "postgres": "PostgreSQL",
    "mysql": "MySQL",
    "excel": "Excel",
    "power bi": "Power BI",
    "tableau": "Tableau",
    "analytics": "Analytics",
    
    # Data Science & ML
    "pandas": "Pandas",
    "numpy": "NumPy",
    "scikit-learn": "Scikit-learn",
    "tensorflow": "TensorFlow",
    "pytorch": "PyTorch",
    "keras": "Keras",
    "machine learning": "Machine Learning",
    "deep learning": "Deep Learning",
    "nlp": "NLP",
    "opencv": "OpenCV",
    
    # Web Development
    "react": "React",
    "angular": "Angular",
    "vue": "Vue",
    "node": "Node.js",
    "express": "Express",
    "django": "Django",
    "flask": "Flask",
    "fastapi": "FastAPI",
    "html": "HTML",
    "css": "CSS",
    
    # Cloud & DevOps
    "aws": "AWS",
    "azure": "Azure",
    "gcp": "Google Cloud Platform",
    "docker": "Docker",
    "kubernetes": "Kubernetes",
    "jenkins": "Jenkins",
    "git": "Git",
    "ci/cd": "CI/CD",
    "linux": "Linux",
    
    # Databases & Big Data
    "spark": "Apache Spark",
    "hadoop": "Hadoop",
    "cassandra": "Cassandra",
    "redis": "Redis",
    "elasticsearch": "Elasticsearch",
    
    # Other Skills
    "agile": "Agile",
    "scrum": "Scrum",
    "statistics": "Statistics",
    "r": "R",
    "spacy": "spaCy",
    "bert": "BERT",
    "transformers": "Transformers",
    "salesforce": "Salesforce",
}

# Configuration
SKILL_MATCH_THRESHOLD = 85  # Fuzzy matching threshold (0-100)
MIN_YEARS_EXPERIENCE = 1  # Minimum years considered
SCORE_WEIGHTS = {
    "semantic_similarity": 0.40,  # Weight for embedding similarity
    "must_have_coverage": 0.35,   # Weight for required skills coverage
    "experience_years": 0.15,      # Weight for years of experience
    "gap_penalty": -0.10           # Penalty for missing must-haves
}

# Scoring thresholds
SHORTLIST_THRESHOLD = 0.65  # Score threshold for shortlisting
REJECT_THRESHOLD = 0.40     # Below this, candidate is rejected

# Education mapping
EDUCATION_LEVELS = {
    "phd": 5,
    "masters": 4,
    "m.s": 4,
    "m.tech": 4,
    "bachelors": 3,
    "b.s": 3,
    "b.tech": 3,
    "b.sc": 3,
    "associate": 2,
    "diploma": 2,
}
