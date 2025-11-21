"""Resume Loader Module"""

import fitz  # PyMuPDF
from docx import Document
import os
import re


def extract_text_from_pdf(file_path: str) -> str:
    """Extract text from PDF"""
    if not os.path.exists(file_path):
        raise ValueError(f"File not found: {file_path}")
    
    try:
        text = ""
        with fitz.open(file_path) as pdf:
            for page in pdf:
                text += page.get_text() + "\n"
        
        if not text.strip():
            raise ValueError("PDF is empty")
        
        return text.strip()
    except Exception as e:
        raise ValueError(f"Error reading PDF: {str(e)}")


def extract_text_from_docx(file_path: str) -> str:
    """Extract text from DOCX"""
    if not os.path.exists(file_path):
        raise ValueError(f"File not found: {file_path}")
    
    try:
        doc = Document(file_path)
        paragraphs = [para.text for para in doc.paragraphs if para.text.strip()]
        
        tables_text = []
        for table in doc.tables:
            for row in table.rows:
                for cell in row.cells:
                    if cell.text.strip():
                        tables_text.append(cell.text)
        
        all_text = paragraphs + tables_text
        
        if not all_text:
            raise ValueError("DOCX is empty")
        
        return "\n".join(all_text).strip()
    except Exception as e:
        raise ValueError(f"Error reading DOCX: {str(e)}")


def load_resume(file_path: str) -> str:
    """Load resume from PDF or DOCX"""
    if not file_path:
        raise ValueError("File path cannot be empty")
    
    if not os.path.exists(file_path):
        raise ValueError(f"File not found: {file_path}")
    
    file_size_mb = os.path.getsize(file_path) / (1024 * 1024)
    if file_size_mb > 10:
        raise ValueError(f"File too large: {file_size_mb:.2f}MB")
    
    ext = os.path.splitext(file_path)[1].lower()
    
    if ext == ".pdf":
        return extract_text_from_pdf(file_path)
    elif ext == ".docx":
        return extract_text_from_docx(file_path)
    else:
        raise ValueError(f"Unsupported format: {ext}")


def validate_resume_content(resume_text: str) -> dict:
    """Validate resume"""
    validation = {
        "is_valid": True,
        "word_count": 0,
        "has_contact_info": False,
        "warnings": [],
        "errors": []
    }
    
    if not resume_text or len(resume_text.strip()) < 50:
        validation["is_valid"] = False
        validation["errors"].append("Resume too short")
        return validation
    
    words = resume_text.split()
    validation["word_count"] = len(words)
    
    if len(words) < 100:
        validation["warnings"].append("Resume is short")
    
    has_email = bool(re.search(r'\b[\w\.-]+@[\w\.-]+\.\w+\b', resume_text))
    has_phone = bool(re.search(r'\+?\d{10,}', resume_text))
    validation["has_contact_info"] = has_email or has_phone
    
    if not validation["has_contact_info"]:
        validation["warnings"].append("No contact info")
    
    return validation