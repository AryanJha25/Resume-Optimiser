"""ATS Scorer"""

import re


def extract_keywords_for_ats(text: str, top_n: int = 20):
    """Extract keywords for ATS"""
    from collections import Counter
    
    stop_words = {
        'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for',
        'of', 'with', 'by', 'from', 'as', 'is', 'was', 'are', 'were'
    }
    
    words = re.findall(r'\b[a-zA-Z]{3,}\b', text.lower())
    keywords = [w for w in words if w not in stop_words]
    
    return [word for word, _ in Counter(keywords).most_common(top_n)]


def calculate_ats_score(resume_text: str, jd_text: str) -> dict:
    """Calculate ATS score"""
    score_breakdown = {
        'keyword_match': 0,
        'formatting': 0,
        'length': 0,
        'sections': 0,
        'action_verbs': 0
    }
    
    resume_lower = resume_text.lower()
    
    # 1. Keyword Match (40 points)
    jd_keywords = extract_keywords_for_ats(jd_text, 20)
    matched = sum(1 for kw in jd_keywords if kw in resume_lower)
    score_breakdown['keyword_match'] = (matched / len(jd_keywords)) * 40 if jd_keywords else 0
    
    # 2. Formatting (20 points)
    formatting_score = 20
    if len(resume_text) > 10000:
        formatting_score -= 5
    if resume_text.count('\n\n') < 3:
        formatting_score -= 5
    score_breakdown['formatting'] = max(0, formatting_score)
    
    # 3. Length (10 points)
    word_count = len(resume_text.split())
    if 300 <= word_count <= 800:
        score_breakdown['length'] = 10
    elif 200 <= word_count <= 1000:
        score_breakdown['length'] = 7
    else:
        score_breakdown['length'] = 4
    
    # 4. Sections (15 points)
    required = ['experience', 'education', 'skills']
    found = sum(1 for s in required if s in resume_lower)
    score_breakdown['sections'] = (found / len(required)) * 15
    
    # 5. Action Verbs (15 points)
    verbs = ['developed', 'built', 'designed', 'implemented', 'created',
             'managed', 'led', 'improved', 'optimized', 'analyzed']
    verb_count = sum(1 for v in verbs if v in resume_lower)
    score_breakdown['action_verbs'] = min((verb_count / 5) * 15, 15)
    
    total = sum(score_breakdown.values())
    
    recommendations = []
    if score_breakdown['keyword_match'] < 20:
        recommendations.append("Add more keywords from job description")
    if score_breakdown['sections'] < 10:
        recommendations.append("Include all major sections")
    if score_breakdown['action_verbs'] < 10:
        recommendations.append("Use more action verbs")
    
    return {
        'total_score': total,
        'breakdown': score_breakdown,
        'matched_keywords': matched,
        'total_keywords': len(jd_keywords),
        'recommendations': recommendations
    }