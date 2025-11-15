from pydantic import BaseModel
from typing import List, Dict, Any

class ResumeSchema(BaseModel):
    personal: Dict[str, Any] = {}
    education: List[Dict[str, Any]] = []
    skills: List[str] = []
    experience: List[Dict[str, Any]] = []
    projects: List[Dict[str, Any]] = []
