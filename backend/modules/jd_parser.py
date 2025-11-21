# """Job Description Parser"""

# import re
# from typing import Dict, List
# from core.config import ALL_TECHNICAL_SKILLS


# def detect_role_type(jd_text: str) -> str:
#     """Detect role type"""
#     jd_lower = jd_text.lower()
    
#     role_mapping = {
#         "Data Science/ML": ['data scientist', 'machine learning', 'ml engineer', 'ai engineer'],
#         "Software Engineering": ['software engineer', 'developer', 'sde', 'backend', 'frontend', 'full stack'],
#         "Data Analytics": ['data analyst', 'business analyst', 'analytics'],
#         "Data Engineering": ['data engineer', 'etl', 'pipeline'],
#         "DevOps/Cloud": ['devops', 'cloud engineer', 'sre'],
#         "Product Management": ['product manager', 'product owner'],
#         "QA/Testing": ['qa engineer', 'test engineer', 'sdet']
#     }
    
#     for role, keywords in role_mapping.items():
#         if any(kw in jd_lower for kw in keywords):
#             return role
    
#     return "General Technical"


# def extract_experience_level(jd_text: str) -> Dict:
#     """Extract experience level"""
#     years_pattern = r'(\d+)\+?\s*(?:to|\-|–)?\s*(\d+)?\s*years?'
#     match = re.search(years_pattern, jd_text, re.IGNORECASE)
    
#     min_years = None
#     max_years = None
    
#     if match:
#         min_years = int(match.group(1))
#         if match.group(2):
#             max_years = int(match.group(2))
    
#     jd_lower = jd_text.lower()
#     if any(word in jd_lower for word in ['junior', 'entry', 'fresher']):
#         level = 'Entry-Level'
#     elif any(word in jd_lower for word in ['senior', 'lead', 'principal']):
#         level = 'Senior'
#     else:
#         level = 'Mid-Level'
    
#     return {
#         'level': level,
#         'min_years': min_years,
#         'max_years': max_years
#     }


# def extract_location(jd_text: str) -> Dict:
#     """Extract location"""
#     location = {
#         'remote': False,
#         'hybrid': False,
#         'onsite': False,
#         'cities': []
#     }
    
#     jd_lower = jd_text.lower()
    
#     if any(w in jd_lower for w in ['remote', 'work from home', 'wfh']):
#         location['remote'] = True
#     if 'hybrid' in jd_lower:
#         location['hybrid'] = True
#     if any(w in jd_lower for w in ['on-site', 'onsite', 'office']):
#         location['onsite'] = True
    
#     cities = ['Bangalore', 'Bengaluru', 'Mumbai', 'Delhi', 'Hyderabad', 
#               'Pune', 'Chennai', 'San Francisco', 'New York', 'Seattle']
    
#     for city in cities:
#         if city.lower() in jd_lower:
#             location['cities'].append(city)
    
#     return location


# def extract_required_skills(jd_text: str) -> List[str]:
#     """Extract skills"""
#     skills = set()
#     jd_lower = jd_text.lower()
    
#     for skill in ALL_TECHNICAL_SKILLS:
#         if skill.lower() in jd_lower:
#             skills.add(skill)
    
#     return sorted(list(skills))


# def parse_job_description(jd_text: str) -> Dict:
#     """Parse JD"""
#     return {
#         'role_type': detect_role_type(jd_text),
#         'experience_level': extract_experience_level(jd_text),
#         'location': extract_location(jd_text),
#         'required_skills': extract_required_skills(jd_text)
#     }


# def generate_jd_summary(parsed_jd: Dict) -> str:
#     """Generate JD summary"""
#     summary = []
    
#     summary.append(f"Role: {parsed_jd['role_type']}")
    
#     exp = parsed_jd['experience_level']
#     if exp['min_years']:
#         summary.append(f"Experience: {exp['min_years']}+ years ({exp['level']})")
#     else:
#         summary.append(f"Level: {exp['level']}")
    
#     loc = parsed_jd['location']
#     modes = []
#     if loc['remote']:
#         modes.append('Remote')
#     if loc['hybrid']:
#         modes.append('Hybrid')
#     if loc['onsite']:
#         modes.append('Onsite')
#     if modes:
#         summary.append(f"Work Mode: {', '.join(modes)}")
    
#     skills = parsed_jd['required_skills']
#     if skills:
#         summary.append(f"Key Skills: {', '.join(skills[:6])}")
    
#     return '\n'.join(summary)


# def compare_resume_to_jd(resume_text: str, parsed_jd: Dict) -> Dict:
#     """Compare resume to JD"""
#     resume_lower = resume_text.lower()
    
#     required_skills = parsed_jd['required_skills']
#     matched = [s for s in required_skills if s.lower() in resume_lower]
#     missing = [s for s in required_skills if s not in matched]
    
#     match_percentage = (len(matched) / len(required_skills) * 100) if required_skills else 0
    
#     return {
#         'match_percentage': match_percentage,
#         'matched_skills': matched,
#         'missing_skills': missing,
#         'total_required': len(required_skills),
#         'total_matched': len(matched)
#     }

"""
JD Parser Module
Parses job descriptions and extracts skills, role type, and experience level
"""

import re
from modules.jd_loader import load_job_description
from core.config import ALL_TECHNICAL_SKILLS


def parse_job_description(jd_text: str) -> dict:
    """Parse JD into structured data"""
    role_type = detect_role_type(jd_text)
    experience_level = detect_experience_level(jd_text)
    required_skills = extract_required_skills(jd_text)

    return {
        "role_type": role_type,
        "experience_level": experience_level,
        "required_skills": required_skills,
        "raw_text": jd_text
    }


def generate_jd_summary(jd_text: str) -> str:
    """Generate a short summary of JD"""
    sentences = re.split(r'(?<=[.!?]) +', jd_text.strip())
    if len(sentences) > 5:
        summary = " ".join(sentences[:5])
    else:
        summary = jd_text.strip()
    return summary


def compare_resume_to_jd(resume_text: str, parsed_jd: dict) -> dict:
    """Compare resume with JD required skills"""
    jd_skills = parsed_jd.get("required_skills", [])
    matched = [skill for skill in jd_skills if skill.lower() in resume_text.lower()]
    missing = [skill for skill in jd_skills if skill.lower() not in resume_text.lower()]

    match_percentage = (len(matched) / len(jd_skills)) * 100 if jd_skills else 100.0

    return {
        "match_percentage": match_percentage,
        "matched_skills": matched,
        "missing_skills": missing,
        "total_required": len(jd_skills),
        "total_matched": len(matched)
    }


# ====== Helper Functions ======

def detect_role_type(jd_text: str) -> str:
    """Detect role type from JD"""
    jd_text_lower = jd_text.lower()
    roles = ["data engineering", "data scientist", "machine learning engineer",
             "business development", "software engineer", "analyst", "intern"]
    for role in roles:
        if role in jd_text_lower:
            return role.title()
    return "General"


def detect_experience_level(jd_text: str) -> dict:
    """Detect experience level from JD text"""
    jd_text_lower = jd_text.lower()
    if "senior" in jd_text_lower or "5+" in jd_text_lower:
        return {"level": "Senior"}
    elif "mid" in jd_text_lower or "2-5" in jd_text_lower:
        return {"level": "Mid"}
    elif "intern" in jd_text_lower or "0-1" in jd_text_lower or "fresher" in jd_text_lower:
        return {"level": "Intern / Entry"}
    return {"level": "Not Specified"}


def extract_required_skills(jd_text: str) -> list:
    """Extract required skills from JD text"""
    skills_found = []
    jd_text_lower = jd_text.lower()
    for skill in ALL_TECHNICAL_SKILLS:
        if skill.lower() in jd_text_lower:
            skills_found.append(skill)
    return skills_found
