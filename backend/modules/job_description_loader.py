'''import fitz  # PyMuPDF
from docx import Document

def load_job_description(file_path: str = None, jd_text: str = None) -> str:
    """
    Load the job description from:
      - a text string (jd_text)
      - OR a file (PDF, DOCX, or TXT)
    """
    if jd_text:
        return jd_text.strip()

    if file_path:
        file_lower = file_path.lower()
        try:
            if file_lower.endswith(".pdf"):
                text = ""
                with fitz.open(file_path) as pdf:
                    for page in pdf:
                        text += page.get_text()
                return text.strip()
            elif file_lower.endswith(".docx"):
                doc = Document(file_path)
                return "\n".join(p.text for p in doc.paragraphs).strip()
            else:  # assume text file
                with open(file_path, "r", encoding="utf-8") as f:
                    return f.read().strip()
        except Exception as e:
            raise ValueError(f"Failed to read job description: {e}")

    raise ValueError("Provide either jd_text or file_path to load the job description.")
'''

def load_job_description(file_path: str = None, jd_text: str = None) -> str:
    """
    Load the job description either from:
      - a text file (.txt)
      - OR directly from a provided string (jd_text)
    """
    if jd_text:
        return jd_text.strip()

    if file_path:
        with open(file_path, "r", encoding="utf-8") as f:
            return f.read().strip()

    raise ValueError("Provide either jd_text or file_path to load the job description.")