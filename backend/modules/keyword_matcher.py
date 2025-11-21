"""Keyword Matcher"""

import re
from collections import Counter


def extract_keywords(text: str, top_n: int = 50):
    """Extract keywords"""
    stop_words = {
        'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for',
        'of', 'with', 'by', 'from', 'as', 'is', 'was', 'are', 'were'
    }
    
    words = re.findall(r'\b[a-zA-Z]{3,}\b', text.lower())
    keywords = [w for w in words if w not in stop_words]
    
    return [word for word, _ in Counter(keywords).most_common(top_n)]


def match_keywords(resume_text: str, jd_text: str) -> dict:
    """Match keywords - FIXED KEYS"""
    resume_keywords = set(extract_keywords(resume_text, 50))
    jd_keywords = set(extract_keywords(jd_text, 50))
    
    matched = resume_keywords & jd_keywords
    missing = jd_keywords - resume_keywords
    
    match_percentage = (len(matched) / len(jd_keywords) * 100) if jd_keywords else 0
    
    return {
        'matched_keywords': sorted(list(matched)),
        'missing_keywords': sorted(list(missing)),
        'match_percentage': match_percentage,
        'total_matched': len(matched),
        'total_missing': len(missing)
    }