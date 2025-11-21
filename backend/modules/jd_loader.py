"""Job Description Loader"""

import os


def load_job_description(file_path: str = None, jd_text: str = None) -> str:
    """Load JD from file or text"""
    if jd_text:
        if not jd_text.strip():
            raise ValueError("JD text cannot be empty")
        return jd_text.strip()
    
    if file_path:
        if not os.path.exists(file_path):
            raise ValueError(f"File not found: {file_path}")
        
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                content = f.read()
            
            if not content.strip():
                raise ValueError("JD file is empty")
            
            return content.strip()
        except UnicodeDecodeError:
            try:
                with open(file_path, "r", encoding="latin-1") as f:
                    content = f.read()
                return content.strip()
            except Exception as e:
                raise ValueError(f"Error reading file: {e}")
        except Exception as e:
            raise ValueError(f"Error reading file: {e}")
    
    raise ValueError("Provide file_path or jd_text")