from pydantic import BaseModel
from typing import List, Dict, Any, Optional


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
