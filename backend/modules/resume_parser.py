"""Resume Parser"""

import re
from typing import Dict, List


def extract_sections(resume_text: str) -> Dict[str, str]:
    """Extract sections"""
    sections = {}
    lines = resume_text.split('\n')
    
    current_section = None
    current_content = []
    
    for line in lines:
        line_upper = line.strip().upper()
        
        if 'SKILLS' in line_upper or 'INTERESTS' in line_upper:
            if current_section:
                sections[current_section] = '\n'.join(current_content)
            current_section = 'skills'
            current_content = [line]
            
        elif 'EXPERIENCE' in line_upper:
            if current_section:
                sections[current_section] = '\n'.join(current_content)
            current_section = 'experience'
            current_content = [line]
            
        elif 'PROJECT' in line_upper:
            if current_section:
                sections[current_section] = '\n'.join(current_content)
            current_section = 'projects'
            current_content = [line]
            
        elif 'EXTRACURRICULAR' in line_upper or 'ACTIVITIES' in line_upper:
            if current_section:
                sections[current_section] = '\n'.join(current_content)
            current_section = 'extracurricular'
            current_content = [line]
            
        elif 'EDUCATION' in line_upper:
            if current_section:
                sections[current_section] = '\n'.join(current_content)
            current_section = 'education'
            current_content = [line]
            
        else:
            if current_section:
                current_content.append(line)
    
    if current_section:
        sections[current_section] = '\n'.join(current_content)
    
    return sections


def split_into_bullets(text: str) -> List[str]:
    """Split into bullets"""
    lines = text.split('\n')
    bullets = []
    current_bullet = []
    
    for line in lines:
        line_stripped = line.strip()
        
        if not line_stripped:
            if current_bullet:
                bullets.append('\n'.join(current_bullet))
                current_bullet = []
            continue
        
        is_bullet = bool(re.match(r'^[\s•·▪▫■□●○◆◇★☆\-–—\*]\s+', line))
        is_number = bool(re.match(r'^\d+\.\s+', line_stripped))
        
        if is_bullet or is_number:
            if current_bullet:
                bullets.append('\n'.join(current_bullet))
            current_bullet = [line]
        else:
            if current_bullet:
                current_bullet.append(line)
            else:
                bullets.append(line)
    
    if current_bullet:
        bullets.append('\n'.join(current_bullet))
    
    return bullets