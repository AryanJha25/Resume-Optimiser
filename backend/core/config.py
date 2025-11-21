"""
Configuration Module
"""

import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

# ========= OpenRouter API Configuration ==========
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY", "")
OPENROUTER_URL = os.getenv(
    "OPENROUTER_URL",
    "https://openrouter.ai/api/v1/chat/completions"
)

# Default model (OpenAI GPT-4o-mini served via OpenRouter)
MODEL_NAME = os.getenv("MODEL_NAME", "openai/gpt-4o-mini")

# LLM Generation Settings
TEMPERATURE = float(os.getenv("TEMPERATURE", "0.3"))
MAX_TOKENS = int(os.getenv("MAX_TOKENS", "180"))

# ========= Rewrite Protection Logic ==========
# Lines containing any of these keywords will NOT be rewritten
SKIP_KEYWORDS = [
    "@", "+91", "contact", "phone", "email", "linkedin", "github",
    "university", "college", "degree", "education",
    "bengaluru", "mumbai", "delhi", "hyderabad", "india"
]

# Section titles that should stay unchanged
PROTECTED_SECTIONS = [
    "education", "experience", "projects", "skills",
    "certifications", "achievements", "extracurricular"
]

# ========= Skill Mapping ==========
ALL_TECHNICAL_SKILLS = [
    'Python', 'Java', 'JavaScript', 'TypeScript', 'C++', 'C#', 'Go', 'Rust',
    'Ruby', 'PHP', 'Scala', 'Kotlin', 'Swift', 'R', 'SQL',
    'React', 'Angular', 'Vue.js', 'Node.js', 'Django', 'Flask', 'FastAPI',
    'MySQL', 'PostgreSQL', 'MongoDB', 'Redis', 'Oracle',
    'AWS', 'Azure', 'GCP', 'Docker', 'Kubernetes', 'Jenkins', 'Git',
    'TensorFlow', 'PyTorch', 'Machine Learning', 'Deep Learning', 'NLP',
    'Pandas', 'NumPy', 'Tableau', 'Power BI', 'Excel'
]

# ========= Strong Action Verbs for Bullet Rewriting ==========
ACTION_VERBS = [
    'Developed', 'Built', 'Designed', 'Implemented', 'Created',
    'Managed', 'Led', 'Improved', 'Optimized', 'Analyzed',
    'Delivered', 'Achieved', 'Increased', 'Reduced', 'Streamlined'
]

# ========= Warnings ==========
if not OPENROUTER_API_KEY:
    print("⚠️ WARNING: OPENROUTER_API_KEY is not set. Resume rewriting will be disabled.")
