# # # # """AI Rewriter"""

# # # # import re
# # # # import requests
# # # # from typing import Dict
# # # # from core.config import (
# # # #     OPENROUTER_API_KEY, OPENROUTER_URL, MODEL_NAME,
# # # #     TEMPERATURE, MAX_TOKENS, ACTION_VERBS, SKIP_KEYWORDS, PROTECTED_SECTIONS
# # # # )
# # # # from ai.prompt_templates import get_bullet_prompt
# # # # from parsers.jd_parser import detect_role_type, extract_required_skills


# # # # def call_llm_api(prompt: str) -> str:
# # # #     """Call API"""
# # # #     headers = {
# # # #         "Authorization": f"Bearer {OPENROUTER_API_KEY}",
# # # #         "Content-Type": "application/json"
# # # #     }
    
# # # #     payload = {
# # # #         "model": MODEL_NAME,
# # # #         "messages": [{"role": "user", "content": prompt}],
# # # #         "temperature": TEMPERATURE,
# # # #         "max_tokens": MAX_TOKENS
# # # #     }
    
# # # #     try:
# # # #         response = requests.post(OPENROUTER_URL, headers=headers, json=payload, timeout=30)
# # # #         if response.status_code == 200:
# # # #             content = response.json()["choices"][0]["message"]["content"].strip()
# # # #             content = content.strip('"').strip("'").strip()
            
# # # #             for prefix in ["improved:", "rewritten:", "enhanced:", "output:"]:
# # # #                 if content.lower().startswith(prefix):
# # # #                     content = content[len(prefix):].strip()
            
# # # #             return content
# # # #         return ""
# # # #     except:
# # # #         return ""


# # # # def should_never_touch(line: str) -> bool:
# # # #     """Check if line is protected"""
# # # #     line_lower = line.lower()
    
# # # #     if any(x in line_lower for x in SKIP_KEYWORDS):
# # # #         return True
    
# # # #     if any(section.lower() in line_lower for section in PROTECTED_SECTIONS):
# # # #         return True
    
# # # #     if any(x in line_lower for x in ["skills", "experience", "projects"]):
# # # #         return True
    
# # # #     if any(x in line_lower for x in ["intern", "engineer", "analyst", "manager"]):
# # # #         return True
    
# # # #     if re.search(r'(January|February|March|April|May|June|July|August|September|October|November|December)\s+\d{4}', line):
# # # #         return True
    
# # # #     if re.search(r'\d{4}\s*[-–—]\s*(Present|\d{4})', line):
# # # #         return True
    
# # # #     if len(line.strip()) < 30:
# # # #         return True
    
# # # #     return False


# # # # def is_bullet_point(line: str) -> bool:
# # # #     """Check if bullet"""
# # # #     if not re.match(r'^[\s•·▪▫■□●○◆◇★☆\-–—\*]\s+', line.strip()):
# # # #         return False
# # # #     if len(line) < 40:
# # # #         return False
# # # #     if should_never_touch(line):
# # # #         return False
# # # #     return True


# # # # def rewrite_bullet_conservative(bullet: str, jd_text: str) -> str:
# # # #     """Rewrite bullet"""
# # # #     role_type = detect_role_type(jd_text)
# # # #     jd_skills = extract_required_skills(jd_text)
    
# # # #     bullet_lower = bullet.lower()
# # # #     missing_skill = next((s for s in jd_skills if s.lower() not in bullet_lower), "relevant skills")
    
# # # #     action_verbs_str = ', '.join(ACTION_VERBS[:5])
# # # #     prompt = get_bullet_prompt(
# # # #         original=bullet,
# # # #         role_type=role_type,
# # # #         missing_skill=missing_skill,
# # # #         action_verbs=action_verbs_str
# # # #     )
    
# # # #     rewritten = call_llm_api(prompt)
    
# # # #     if not rewritten or len(rewritten) < 30:
# # # #         return bullet
# # # #     if len(rewritten) > len(bullet) * 1.4:
# # # #         return bullet
    
# # # #     original_words = set(bullet.lower().split())
# # # #     rewritten_words = set(rewritten.lower().split())
    
# # # #     if len(original_words & rewritten_words) / len(original_words) < 0.5:
# # # #         return bullet
    
# # # #     return rewritten


# # # # def rewrite_resume_line(line: str, jd_text: str, section_type: str = "experience") -> str:
# # # #     """Main rewrite function"""
# # # #     if should_never_touch(line):
# # # #         return line
# # # #     if not is_bullet_point(line):
# # # #         return line
# # # #     return rewrite_bullet_conservative(line, jd_text)

# # # """
# # # AI Rewriter Module
# # # Conservative bullet point rewriting (updated to allow meaningful improvements)
# # # """

# # # import re
# # # import requests
# # # from typing import Dict

# # # from core.config import (
# # #     OPENROUTER_API_KEY, OPENROUTER_URL, MODEL_NAME,
# # #     TEMPERATURE, MAX_TOKENS, ACTION_VERBS,
# # #     SKIP_KEYWORDS, PROTECTED_SECTIONS
# # # )

# # # from ai.prompt_templates import get_bullet_prompt
# # # from parsers.jd_parser import detect_role_type, extract_required_skills


# # # def call_llm_api(prompt: str) -> str:
# # #     """Call OpenRouter API"""
# # #     headers = {
# # #         "Authorization": f"Bearer {OPENROUTER_API_KEY}",
# # #         "Content-Type": "application/json"
# # #     }

# # #     payload = {
# # #         "model": MODEL_NAME,
# # #         "messages": [{"role": "user", "content": prompt}],
# # #         "temperature": TEMPERATURE,
# # #         "max_tokens": MAX_TOKENS
# # #     }

# # #     try:
# # #         response = requests.post(OPENROUTER_URL, headers=headers, json=payload, timeout=30)
# # #         if response.status_code == 200:
# # #             content = response.json()["choices"][0]["message"]["content"].strip()
# # #             content = content.strip('"').strip("'").strip()

# # #             # Remove prefixes like "improved:", "rewritten:", etc.
# # #             for prefix in ["improved:", "rewritten:", "enhanced:", "output:"]:
# # #                 if content.lower().startswith(prefix):
# # #                     content = content[len(prefix):].strip()

# # #             return content
# # #         return ""
# # #     except Exception:
# # #         return ""


# # # def should_never_touch(line: str) -> bool:
# # #     """Decide if a line should never be touched"""
# # #     line_lower = line.lower()

# # #     # Personal info / protected keywords
# # #     if any(x in line_lower for x in SKIP_KEYWORDS):
# # #         return True

# # #     # Protected sections
# # #     if any(section.lower() in line_lower for section in PROTECTED_SECTIONS):
# # #         return True

# # #     # Section headers
# # #     if any(x in line_lower for x in [
# # #         "skills", "experience", "projects", "extracurricular", "education"
# # #     ]):
# # #         return False  # allow rewriting inside these sections

# # #     # Dates
# # #     if re.search(r'(January|February|March|April|May|June|July|August|September|October|November|December)\s+\d{4}', line):
# # #         return True
# # #     if re.search(r'\d{4}\s*[-–—]\s*(Present|\d{4})', line):
# # #         return True

# # #     # Very short lines
# # #     if len(line.strip()) < 20:  # allow shorter bullets
# # #         return True

# # #     return False


# # # def is_bullet_point(line: str) -> bool:
# # #     """Check if line is a bullet point"""
# # #     if not re.match(r'^[\s•·▪▫■□●○◆◇★☆\-–—\*]\s+', line.strip()):
# # #         return False
# # #     if len(line.strip()) < 20:  # allow shorter bullets
# # #         return False
# # #     if should_never_touch(line):
# # #         return False
# # #     return True


# # # def rewrite_bullet_conservative(bullet: str, jd_text: str) -> str:
# # #     """Rewrite a bullet point with conservative rules (updated)"""
# # #     role_type = detect_role_type(jd_text)
# # #     jd_skills = extract_required_skills(jd_text)

# # #     bullet_lower = bullet.lower()
# # #     missing_skill = next((s for s in jd_skills if s.lower() not in bullet_lower), None)
# # #     if not missing_skill:
# # #         missing_skill = "any relevant skill"

# # #     action_verbs_str = ', '.join(ACTION_VERBS[:5])
# # #     prompt = get_bullet_prompt(
# # #         original=bullet,
# # #         role_type=role_type,
# # #         missing_skill=missing_skill,
# # #         action_verbs=action_verbs_str
# # #     )

# # #     rewritten = call_llm_api(prompt)

# # #     # Safety checks (less strict)
# # #     if not rewritten or len(rewritten) < 20:
# # #         return bullet
# # #     if len(rewritten) > len(bullet) * 2.0:
# # #         return bullet

# # #     original_words = set(bullet.lower().split())
# # #     rewritten_words = set(rewritten.lower().split())

# # #     # Allow more flexible rewriting
# # #     overlap_ratio = len(original_words & rewritten_words) / max(len(original_words), 1)
# # #     if overlap_ratio < 0.3:  # previously 0.5
# # #         return rewritten

# # #     return rewritten


# # # def rewrite_resume_line(line: str, jd_text: str, section_type: str = "experience") -> str:
# # #     """Rewrite a resume line if eligible"""
# # #     if should_never_touch(line):
# # #         return line
# # #     if not is_bullet_point(line):
# # #         return line
# # #     return rewrite_bullet_conservative(line, jd_text)
# # """
# # AI Rewriter Module
# # Conservative bullet point rewriting with debugging
# # """

# # import re
# # import requests
# # from typing import Dict

# # from core.config import (
# #     OPENROUTER_API_KEY, OPENROUTER_URL, MODEL_NAME,
# #     TEMPERATURE, MAX_TOKENS, ACTION_VERBS,
# #     SKIP_KEYWORDS, PROTECTED_SECTIONS
# # )

# # from ai.prompt_templates import get_bullet_prompt
# # from parsers.jd_parser import detect_role_type, extract_required_skills


# # def call_llm_api(prompt: str) -> str:
# #     """Call LLM API (OpenRouter / GPT)"""
# #     headers = {
# #         "Authorization": f"Bearer {OPENROUTER_API_KEY}",
# #         "Content-Type": "application/json"
# #     }
# #     payload = {
# #         "model": MODEL_NAME,
# #         "messages": [{"role": "user", "content": prompt}],
# #         "temperature": TEMPERATURE,
# #         "max_tokens": MAX_TOKENS
# #     }

# #     try:
# #         response = requests.post(OPENROUTER_URL, headers=headers, json=payload, timeout=30)
# #         if response.status_code == 200:
# #             content = response.json()["choices"][0]["message"]["content"].strip()
# #             content = content.strip('"').strip("'").strip()
# #             # Remove prefixes like "improved:", "rewritten:", etc.
# #             for prefix in ["improved:", "rewritten:", "enhanced:", "output:"]:
# #                 if content.lower().startswith(prefix):
# #                     content = content[len(prefix):].strip()
# #             return content
# #         return ""
# #     except Exception as e:
# #         print(f"⚠️ LLM API call failed: {e}")
# #         return ""


# # def should_never_touch(line: str) -> bool:
# #     """Check if a line must not be rewritten"""
# #     line_lower = line.lower()
# #     if any(x in line_lower for x in SKIP_KEYWORDS):
# #         return True
# #     if any(section.lower() in line_lower for section in PROTECTED_SECTIONS):
# #         return True
# #     if any(x in line_lower for x in ["skills", "experience", "projects", "extracurricular", "education"]):
# #         return True
# #     if any(x in line_lower for x in ["intern", "engineer", "analyst", "manager"]):
# #         return True
# #     if re.search(r'(January|February|March|April|May|June|July|August|September|October|November|December)\s+\d{4}', line):
# #         return True
# #     if re.search(r'\d{4}\s*[-–—]\s*(Present|\d{4})', line):
# #         return True
# #     if len(line.strip()) < 20:
# #         return True
# #     return False


# # def is_bullet_point(line: str) -> bool:
# #     """Detect if a line is a bullet point"""
# #     line_stripped = line.strip()
# #     if not line_stripped:
# #         return False
# #     # Match bullet symbols or numbered bullets
# #     if re.match(r'^[\s•·▪▫■□●○◆◇★☆\-–—\*\d\.]+\s+', line_stripped):
# #         return True
# #     # Also accept plain text lines >20 chars that are not protected
# #     if len(line_stripped) > 20 and not should_never_touch(line):
# #         return True
# #     return False


# # def rewrite_bullet_conservative(bullet: str, jd_text: str) -> str:
# #     """Rewrite a single bullet point conservatively"""
# #     role_type = detect_role_type(jd_text)
# #     jd_skills = extract_required_skills(jd_text)

# #     bullet_lower = bullet.lower()
# #     missing_skill = next((s for s in jd_skills if s.lower() not in bullet_lower), "relevant skills")

# #     action_verbs_str = ', '.join(ACTION_VERBS[:5])
# #     prompt = get_bullet_prompt(
# #         original=bullet,
# #         role_type=role_type,
# #         missing_skill=missing_skill,
# #         action_verbs=action_verbs_str
# #     )

# #     rewritten = call_llm_api(prompt)

# #     # Safety checks
# #     if not rewritten or len(rewritten) < 20:
# #         return bullet
# #     if len(rewritten) > len(bullet) * 1.6:
# #         return bullet

# #     original_words = set(bullet.lower().split())
# #     rewritten_words = set(rewritten.lower().split())
# #     if len(original_words & rewritten_words) / len(original_words) < 0.3:
# #         return bullet

# #     # Debug log
# #     if rewritten != bullet:
# #         print(f"   🔄 Rewriting bullet:\n      BEFORE: {bullet[:70]}...\n      AFTER : {rewritten[:70]}...")

# #     return rewritten


# # def rewrite_resume_line(line: str, jd_text: str, section_type: str = "experience") -> str:
# #     """Rewrite a single line of resume if applicable"""
# #     if should_never_touch(line):
# #         return line
# #     if not is_bullet_point(line):
# #         return line
# #     rewritten = rewrite_bullet_conservative(line, jd_text)
# #     return rewritten if rewritten else line



# """
# AI Rewriter Module
# Rewrites resume bullet points to better match the job description.
# """
# """
# import re
# import requests
# from typing import List

# from core.config import (
#     OPENROUTER_API_KEY,
#     OPENROUTER_URL,
#     MODEL_NAME,
#     TEMPERATURE,
#     MAX_TOKENS,
#     ACTION_VERBS,
#     SKIP_KEYWORDS,
#     PROTECTED_SECTIONS,
# )

# from .prompt_templates import get_bullet_prompt
# from .jd_parser import detect_role_type, extract_required_skills


# # ========= LLM Call =========


# def call_llm_api(prompt: str) -> str:
#     """Call LLM via OpenRouter (or any compatible API)."""
#     if not OPENROUTER_API_KEY:
#         # No key -> cannot rewrite, return empty to fallback
#         print("⚠️ OPENROUTER_API_KEY not set – skipping rewrite.")
#         return ""

#     headers = {
#         "Authorization": f"Bearer {OPENROUTER_API_KEY}",
#         "Content-Type": "application/json",
#     }

#     payload = {
#         "model": MODEL_NAME,
#         "messages": [{"role": "user", "content": prompt}],
#         "temperature": TEMPERATURE,
#         "max_tokens": MAX_TOKENS,
#     }

#     try:
#         resp = requests.post(OPENROUTER_URL, headers=headers, json=payload, timeout=30)
#         if resp.status_code == 200:
#             content = resp.json()["choices"][0]["message"]["content"].strip()
#             content = content.strip('"').strip("'").strip()

#             # Strip prefixes like "Improved:" etc.
#             for prefix in ["improved:", "rewritten:", "enhanced:", "output:", "bullet:"]:
#                 if content.lower().startswith(prefix):
#                     content = content[len(prefix) :].strip()
#             return content
#         else:
#             print(f"⚠️ LLM API error {resp.status_code}: {resp.text}")
#             return ""
#     except Exception as e:
#         print(f"⚠️ LLM API exception: {e}")
#         return ""


# # ========= Heuristics: what to rewrite =========


# def should_never_touch(line: str) -> bool:
#     """
#     Decide if a line must NOT be rewritten.
#     Protect personal info, headings, pure dates, etc.
#     """
#     line_strip = line.strip()
#     line_lower = line_strip.lower()

#     # Very short lines are usually headings or noise
#     if len(line_strip) < 20:
#         return True

#     # Personal info: email, phone, links
#     if any(x in line_lower for x in ["@", "+91", "contact", "phone", "email", "linkedin", "github"]):
#         return True

#     # Protected keywords from config
#     if any(x in line_lower for x in SKIP_KEYWORDS):
#         return True

#     # Section headings – ALL CAPS short lines
#     if line_strip.isupper() and len(line_strip) < 40:
#         return True

#     # Dates like "March 2024 – Present"
#     if re.search(
#         r"\b(January|February|March|April|May|June|July|August|September|October|November|December)\s+\d{4}",
#         line,
#     ):
#         return True
#     if re.search(r"\d{4}\s*[-–—]\s*(Present|\d{4})", line):
#         return True

#     # Protected sections by name (we don't want to rewrite section titles themselves)
#     if any(section.lower() in line_lower for section in PROTECTED_SECTIONS):
#         return True

#     return False


# def is_bullet_point(line: str) -> bool:
#     """
#     Check if a line looks like a bullet point that can be rewritten.
#     """
#     if not line.strip():
#         return False

#     # Starts with bullet symbol or dash
#     bullet_match = re.match(r"^[\s•·▪▫■□●○◆◇★☆\-–—\*]\s+", line.strip())
#     if bullet_match and len(line.strip()) > 30 and not should_never_touch(line):
#         return True

#     return False


# # ========= Bullet Rewriting =========


# def rewrite_bullet_conservative(bullet: str, jd_text: str) -> str:
#     """
#     Rewrite a single bullet point to better match the JD,
#     but keep length and meaning similar.
#     """
#     role_type = detect_role_type(jd_text)
#     jd_skills = extract_required_skills(jd_text)

#     bullet_lower = bullet.lower()

#     # Find one missing skill from JD to gently bring in
#     missing_skill = None
#     for skill in jd_skills[:10]:
#         if skill.lower() not in bullet_lower:
#             missing_skill = skill
#             break
#     if not missing_skill:
#         missing_skill = "relevant skills"

#     action_verbs_str = ", ".join(ACTION_VERBS[:5])

#     prompt = get_bullet_prompt(
#         original=bullet,
#         role_type=role_type,
#         missing_skill=missing_skill,
#         action_verbs=action_verbs_str,
#     )

#     rewritten = call_llm_api(prompt)

#     # Guardrails
#     if not rewritten or len(rewritten) < 25:
#         return bullet
#     if len(rewritten) > len(bullet) * 1.8:  # don't explode length
#         return bullet

#     # Check overlap – don't allow a totally unrelated sentence
#     original_words = {w.lower() for w in bullet.split() if len(w) > 3}
#     rewritten_words = {w.lower() for w in rewritten.split() if len(w) > 3}
#     if original_words:
#         common = original_words & rewritten_words
#         overlap = len(common) / len(original_words)
#         if overlap < 0.3:
#             # Too different – reject
#             return bullet

#     return rewritten


# def rewrite_resume_line(line: str, jd_text: str) -> str:
#     """
#     Rewrite a single line if it looks like a bullet and is safe to touch.
#     """
#     if should_never_touch(line):
#         return line
#     if not is_bullet_point(line):
#         return line
#     return rewrite_bullet_conservative(line, jd_text)


# # ========= Public helper: rewrite full resume =========


# def rewrite_resume(resume_text: str, jd_text: str) -> str:
#     """
#     Rewrite the whole resume text line-by-line.
#     Only bullet lines get modified, others stay the same.
#     """
#     lines = resume_text.splitlines()
#     new_lines = []

#     for line in lines:
#         try:
#             new_line = rewrite_resume_line(line, jd_text)
#         except Exception as e:
#             print(f"⚠️ Rewrite failed for line: {e}")
#             new_line = line
#         new_lines.append(new_line)

#     return "\n".join(new_lines)



import re
import requests
from typing import Dict, List

# =============================
# Configuration (from core.config)
# =============================
from core.config import (
    OPENROUTER_API_KEY,
    OPENROUTER_URL,
    MODEL_NAME,
    TEMPERATURE,
    MAX_TOKENS,
)


# =============================
# Core LLM Call
# =============================

def call_llm_api(prompt: str, temperature: float = None, max_tokens: int = None) -> str:
    """
    Call OpenRouter API with proper error handling.
    Uses only requests library.
    """
    if not OPENROUTER_API_KEY:
        print("⚠ OPENROUTER_API_KEY not set – skipping rewrite.")
        return ""

    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json",
        # Optional metadata for OpenRouter dashboard:
        "HTTP-Referer": "https://resume-optimizer.local",
        "X-Title": "Resume Optimizer",
    }

    payload = {
        "model": MODEL_NAME,
        "messages": [{"role": "user", "content": prompt}],
        "temperature": temperature if temperature is not None else TEMPERATURE,
        "max_tokens": max_tokens if max_tokens is not None else MAX_TOKENS,
    }

    try:
        response = requests.post(
            OPENROUTER_URL,
            headers=headers,
            json=payload,
            timeout=30,
        )

        if response.status_code == 200:
            content = response.json()["choices"][0]["message"]["content"].strip()
            return content
        else:
            print(f"⚠ API Error {response.status_code}: {response.text[:200]}")
            return ""

    except requests.exceptions.Timeout:
        print("⚠ Request timeout - API took too long to respond")
        return ""
    except requests.exceptions.RequestException as e:
        print(f"⚠ Network error: {e}")
        return ""
    except Exception as e:
        print(f"⚠ Unexpected error: {e}")
        return ""


# =============================
# Keyword & Role Extraction
# =============================

def extract_jd_keywords(job_description: str) -> Dict[str, List[str]]:
    """
    Extract key technical skills and keywords from job description.
    Pure Python - regex + string matching.
    """
    keywords: Dict[str, List[str]] = {
        "technical_skills": [],
        "tools": [],
        "soft_skills": [],
        "action_verbs": [],
    }

    jd_lower = job_description.lower()

    # Technical skills patterns
    tech_patterns = [
        r'\b(Python|Java|JavaScript|SQL|C\+\+|R|Scala|Go|Ruby|Kotlin|Swift)\b',
        r'\b(TensorFlow|PyTorch|Keras|Scikit-learn|Pandas|NumPy|OpenCV)\b',
        r'\b(Machine Learning|Deep Learning|NLP|Computer Vision|AI|Data Science)\b',
        r'\b(AWS|Azure|GCP|Google Cloud|Docker|Kubernetes|CI/CD|Jenkins)\b',
        r'\b(React|Node\.js|Django|Flask|FastAPI|Angular|Vue|Express)\b',
        r'\b(MySQL|PostgreSQL|MongoDB|Redis|DynamoDB|Cassandra|Oracle)\b',
        r'\b(Git|GitHub|GitLab|Jira|Confluence|Agile|Scrum|Kanban)\b',
        r'\b(REST API|GraphQL|Microservices|Serverless|Lambda)\b',
        r'\b(Linux|Unix|Bash|Shell|Windows Server)\b',
        r'\b(Tableau|Power BI|Excel|Matplotlib|Seaborn|Plotly)\b',
    ]

    for pattern in tech_patterns:
        matches = re.findall(pattern, job_description, re.IGNORECASE)
        keywords["technical_skills"].extend(matches)

    keywords["technical_skills"] = list(set(keywords["technical_skills"]))

    tools_list = [
        "Power BI", "Tableau", "Excel", "Jupyter", "VS Code", "Visual Studio",
        "Linux", "Unix", "Postman", "Swagger", "Prometheus", "Grafana",
        "Apache", "Nginx", "Elasticsearch", "Kafka", "Spark",
    ]
    keywords["tools"] = [tool for tool in tools_list if tool.lower() in jd_lower]

    soft_skills = [
        "collaboration", "leadership", "communication", "problem-solving",
        "problem solving", "analytical", "team player", "innovative",
        "creative", "strategic", "critical thinking", "adaptable",
        "detail-oriented", "self-motivated",
    ]
    keywords["soft_skills"] = [skill for skill in soft_skills if skill in jd_lower]

    action_verbs = [
        "develop", "build", "implement", "design", "optimize",
        "lead", "manage", "create", "analyze", "improve",
        "collaborate", "drive", "deliver", "execute", "architect",
    ]
    keywords["action_verbs"] = [verb for verb in action_verbs if verb in jd_lower]

    return keywords


def detect_role_type(job_description: str) -> str:
    """
    Detect the type of role from job description via keyword mapping.
    """
    jd_lower = job_description.lower()

    role_mapping = {
        "Data Science/ML": [
            "data scientist", "machine learning engineer", "ml engineer",
            "ai engineer", "deep learning", "nlp engineer",
        ],
        "Software Engineering": [
            "software engineer", "software developer", "developer",
            "backend engineer", "frontend engineer", "full stack",
            "sde", "application developer",
        ],
        "Data Analytics": [
            "data analyst", "business analyst", "analytics engineer",
            "business intelligence", "reporting analyst",
        ],
        "Data Engineering": [
            "data engineer", "etl developer", "pipeline engineer",
            "big data engineer", "data architect",
        ],
        "DevOps/Cloud": [
            "devops engineer", "cloud engineer", "sre", "site reliability",
            "infrastructure engineer", "platform engineer",
        ],
        "Product Management": [
            "product manager", "pm", "product owner", "product lead",
            "technical product manager",
        ],
        "QA/Testing": [
            "qa engineer", "test engineer", "sdet", "quality assurance",
            "automation engineer",
        ],
    }

    for role, keywords in role_mapping.items():
        if any(keyword in jd_lower for keyword in keywords):
            return role

    return "General"


# =============================
# Single Line Rewrite
# =============================

def rewrite_resume_line(
    resume_line: str,
    job_description: str,
    section: str = "experience",
) -> str:
    """
    Rewrite a single resume line to match job description.
    """

    skip_keywords = [
        "@", "+91", "contact", "phone", "email", "linkedin", "github",
        "university", "college", "degree", "date", "education",
        "bengaluru", "mumbai", "delhi", "india",
    ]

    if not resume_line.strip() or len(resume_line.strip()) < 20:
        return resume_line

    line_lower = resume_line.lower()
    if any(word in line_lower for word in skip_keywords):
        return resume_line

    if re.search(r'\d{4}\s*[-–]\s*\d{4}', resume_line):
        return resume_line

    jd_keywords = extract_jd_keywords(job_description)
    role_type = detect_role_type(job_description)

    if section.lower() in ["skills", "skill", "technical skills"]:
        tech_skills_str = ", ".join(jd_keywords["technical_skills"][:8]) or "relevant technical skills"
        tools_str = ", ".join(jd_keywords["tools"][:5]) or "industry tools"

        prompt = f"""You are a resume optimization expert. Enhance this skills line to match the job requirements.

Original: "{resume_line}"

Job Role: {role_type}
Required Skills: {tech_skills_str}
Tools: {tools_str}

Instructions:
1. Keep ALL existing skills mentioned
2. Add 2-3 relevant skills from the requirements that fit naturally
3. Organize clearly and professionally
4. Make it ATS-friendly
5. Return ONLY the enhanced line, no explanations

Enhanced line:"""

    else:
        tech_skills_str = ", ".join(jd_keywords["technical_skills"][:6]) or "relevant skills"
        tools_str = ", ".join(jd_keywords["tools"][:4]) or "tools"
        verbs_str = ", ".join(jd_keywords["action_verbs"][:5]) or "Developed, Implemented, Built, Designed, Led"

        prompt = f"""You are an expert resume writer. Rewrite this resume bullet point for a {role_type} role.

Original: "{resume_line}"

Job Requirements: {tech_skills_str}
Tools mentioned: {tools_str}

CRITICAL RULES:
1. Use strong action verbs: {verbs_str}
2. Keep ALL numbers, percentages, and metrics from original
3. Naturally incorporate 1-2 relevant keywords from requirements
4. Maintain the core achievement - DO NOT fabricate
5. Keep it concise (max 2 lines)
6. DO NOT change company names, dates, or proper nouns
7. Make it ATS-optimized and impactful
8. Return ONLY the rewritten bullet point, no extra text

Rewritten bullet:"""

    rewritten = call_llm_api(prompt, temperature=0.35, max_tokens=180)

    if not rewritten or len(rewritten) < 15:
        return resume_line

    rewritten = rewritten.strip('"').strip("'").strip()

    prefixes = ["rewritten:", "output:", "result:", "enhanced:", "bullet:", "answer:"]
    for prefix in prefixes:
        if rewritten.lower().startswith(prefix):
            rewritten = rewritten[len(prefix):].strip()

    if len(rewritten) > 400:
        return resume_line

    original_words = {w.lower() for w in resume_line.split() if len(w) > 3}
    rewritten_words = {w.lower() for w in rewritten.split() if len(w) > 3}

    if original_words and rewritten_words:
        common_words = original_words & rewritten_words
        overlap_ratio = len(common_words) / max(len(original_words), 1)
        if overlap_ratio < 0.2:
            return resume_line

    return rewritten


# =============================
# Resume-level Rewrite Helpers
# =============================

def rewrite_resume_lines(resume_lines: List[str], job_description: str) -> List[str]:
    """
    Rewrite multiple resume lines (list in, list out).
    """
    rewritten_resume: List[str] = []

    for line in resume_lines:
        if line.strip():
            rewritten_line = rewrite_resume_line(line, job_description)
            rewritten_resume.append(rewritten_line)
        else:
            rewritten_resume.append("")

    return rewritten_resume


def rewrite_resume(resume_text: str, job_description: str) -> str:
    """
    Public function used by server.py

    Takes full resume text, splits into lines,
    rewrites where appropriate, and returns
    full rewritten text.
    """
    lines = resume_text.splitlines()
    rewritten_lines = rewrite_resume_lines(lines, job_description)
    return "\n".join(rewritten_lines)


# =============================
# Keyword Match Utilities
# =============================

def calculate_keyword_match(resume_text: str, jd_keywords: Dict) -> float:
    """
    Calculate keyword match percentage.
    """
    resume_lower = resume_text.lower()

    all_keywords = (
        jd_keywords.get("technical_skills", [])
        + jd_keywords.get("tools", [])
    )

    if not all_keywords:
        return 0.0

    matched = sum(1 for kw in all_keywords if kw.lower() in resume_lower)
    return (matched / len(all_keywords)) * 100


def get_missing_keywords(resume_text: str, jd_keywords: Dict) -> List[str]:
    """
    Get list of keywords missing from resume.
    """
    resume_lower = resume_text.lower()

    all_keywords = (
        jd_keywords.get("technical_skills", [])
        + jd_keywords.get("tools", [])
    )

    missing = [kw for kw in all_keywords if kw.lower() not in resume_lower]
    return missing


def suggest_improvements(resume_text: str, job_description: str) -> Dict:
    """
    Suggest improvements for resume based on JD.
    """
    jd_keywords = extract_jd_keywords(job_description)
    role_type = detect_role_type(job_description)

    match_score = calculate_keyword_match(resume_text, jd_keywords)
    missing = get_missing_keywords(resume_text, jd_keywords)

    suggestions = {
        "role_type": role_type,
        "match_score": match_score,
        "missing_keywords": missing[:10],
        "total_missing": len(missing),
        "recommendations": [],
    }

    if match_score < 50:
        suggestions["recommendations"].append(
            "Add more relevant technical skills from the job description."
        )

    if match_score < 70:
        suggestions["recommendations"].append(
            "Incorporate key tools and frameworks mentioned in the JD."
        )

    if len(missing) > 5:
        suggestions["recommendations"].append(
            f"Consider adding these skills: {', '.join(missing[:5])}"
        )

    return suggestions

