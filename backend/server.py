from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel
from typing import List, Dict, Any, Optional
from pathlib import Path
import uuid
import io

import PyPDF2
from docx import Document as DocxDocument
import textstat  # make sure: pip install textstat

# ✅ Import from backend/modules and backend/core
from modules.ats_scorer import calculate_ats_score
from modules.keyword_matcher import match_keywords
from modules.jd_parser import parse_job_description, compare_resume_to_jd
from modules.rewriter import rewrite_resume


# ========= Paths =========

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "output"
OUTPUT_DIR.mkdir(exist_ok=True)


# ========= FastAPI App =========

app = FastAPI(title="AI Resume Optimizer API", version="1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # you can restrict this later
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ========= Response Model =========


class OptimizationResponse(BaseModel):
    analysis_id: str
    ats_score: int
    relevance_score: int
    readability_score: int
    covered_keywords: List[str]
    missing_keywords: List[str]
    experience_scores: List[Dict[str, Any]] = []
    suggestions: List[str] = []
    optimized_content: str
    cover_letter: str
    file_download: Optional[str] = None


# ========= Helper Functions =========


def extract_text_from_pdf_bytes(file_content: bytes) -> str:
    """Extract text from PDF bytes using PyPDF2."""
    reader = PyPDF2.PdfReader(io.BytesIO(file_content))
    text_chunks = []
    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text_chunks.append(page_text)
    text = "\n".join(text_chunks).strip()
    if not text:
        raise ValueError("Unable to extract text from PDF (possibly scanned).")
    return text


def extract_text_from_docx_bytes(file_content: bytes) -> str:
    """Extract text from DOCX bytes using python-docx."""
    doc = DocxDocument(io.BytesIO(file_content))
    paragraphs = [p.text for p in doc.paragraphs if p.text.strip()]
    text = "\n".join(paragraphs).strip()
    if not text:
        raise ValueError("DOCX appears to be empty.")
    return text


def extract_document_text(file_bytes: bytes, filename: str) -> str:
    """Handle PDF / DOCX from uploaded files."""
    name_lower = filename.lower()
    if name_lower.endswith(".pdf"):
        return extract_text_from_pdf_bytes(file_bytes)
    elif name_lower.endswith((".docx", ".doc")):
        return extract_text_from_docx_bytes(file_bytes)
    else:
        raise HTTPException(
            status_code=400,
            detail="Unsupported file format. Please upload a PDF or DOCX.",
        )


def calculate_readability_score(text: str) -> int:
    """Return a 0–100 readability score using Flesch Reading Ease."""
    try:
        flesch = textstat.flesch_reading_ease(text)
        score = max(0, min(100, int(flesch)))
        return score
    except Exception:
        return 0


def save_text_as_docx(content: str, output_filename: str = "tailored_resume.docx") -> str:
    """Save plain text into a simple DOCX in backend/output."""
    output_path = OUTPUT_DIR / output_filename
    doc = DocxDocument()
    for line in content.splitlines():
        doc.add_paragraph(line)
    doc.save(output_path)
    return str(output_path)


def build_simple_cover_letter(jd_text: str, matched_keywords: List[str]) -> str:
    """Generate a simple, non-AI cover letter using JD + keywords."""
    top_keywords = (
        ", ".join(matched_keywords[:8]) if matched_keywords else "relevant skills and experience"
    )

    return (
        "Dear Hiring Manager,\n\n"
        "I am excited to apply for this opportunity. Based on the job description, "
        f"my background aligns closely with your requirements, especially in {top_keywords}. "
        "I have worked on projects and responsibilities that reflect the skills and qualities you are seeking.\n\n"
        "I would welcome the chance to further discuss how I can contribute to your team.\n\n"
        "Sincerely,\n"
        "[Your Name]"
    )


# ========= API Routes =========


@app.get("/")
def home():
    return {"message": "✅ AI Resume Optimizer Backend Running"}


@app.post("/api/analyze-resume", response_model=OptimizationResponse)
async def analyze_resume(
    resume: UploadFile = File(...),
    jd: Optional[UploadFile] = File(None),
    jd_text: Optional[str] = Form(None),
):
    """
    Main analysis endpoint.

    Expects:
      - resume: PDF or DOCX (required)
      - jd: PDF or DOCX (optional)
      - jd_text: raw text JD (optional if jd is not provided)
    """

    # -------- 1. Load resume text --------
    try:
        resume_bytes = await resume.read()
        if not resume_bytes:
            raise HTTPException(status_code=400, detail="Resume file is empty.")
        resume_text = extract_document_text(resume_bytes, resume.filename)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Failed to read resume: {e}")

    # -------- 2. Load JD text --------
    if jd is not None:
        try:
            jd_bytes = await jd.read()
            if not jd_bytes:
                raise HTTPException(status_code=400, detail="Job description file is empty.")
            jd_text_final = extract_document_text(jd_bytes, jd.filename)
        except HTTPException:
            raise
        except Exception as e:
            raise HTTPException(status_code=400, detail=f"Failed to read job description: {e}")
    elif jd_text is not None and jd_text.strip():
        jd_text_final = jd_text.strip()
    else:
        raise HTTPException(
            status_code=400,
            detail="Please provide a job description file or text.",
        )

    # -------- 3. ATS score & keyword analysis --------
    ats_result = calculate_ats_score(resume_text, jd_text_final)
    kw_result = match_keywords(resume_text, jd_text_final)

    parsed_jd = parse_job_description(jd_text_final)
    jd_comparison = compare_resume_to_jd(resume_text, parsed_jd)

    ats_score = int(ats_result["total_score"])
    relevance_score = int(jd_comparison.get("match_percentage", kw_result["match_percentage"]))
    readability_score = calculate_readability_score(resume_text)

    covered_keywords = kw_result["matched_keywords"]
    missing_keywords = kw_result["missing_keywords"]

    # -------- 4. Optimized content (currently: original text) --------
    optimized_content = resume_text

    # -------- 5. Simple cover letter (non-AI) --------
    cover_letter = build_simple_cover_letter(jd_text_final, covered_keywords)

    # -------- 6. Save a DOCX for download (in backend/output) --------
    output_filename = "tailored_resume.docx"
    saved_path = save_text_as_docx(optimized_content, output_filename)

    analysis_id = str(uuid.uuid4())

    response = OptimizationResponse(
        analysis_id=analysis_id,
        ats_score=ats_score,
        relevance_score=relevance_score,
        readability_score=readability_score,
        covered_keywords=covered_keywords,
        missing_keywords=missing_keywords,
        experience_scores=[],
        suggestions=ats_result.get("recommendations", []),
        optimized_content=optimized_content,
        cover_letter=cover_letter,
        file_download=output_filename,  # just the name; frontend builds URL
    )

    return response


@app.get("/api/download/{filename}")
async def download_file(filename: str):
    """Serve a generated DOCX file from backend/output/ to the frontend."""
    file_path = OUTPUT_DIR / filename
    if not file_path.exists():
        raise HTTPException(status_code=404, detail="File not found.")
    return FileResponse(
        path=str(file_path),
        media_type="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        filename=file_path.name,
    )
