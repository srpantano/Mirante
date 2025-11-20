from pydantic import BaseModel
from datetime import datetime

class CodeSnippetRequest(BaseModel):
    code: str

class AnalysisResponse(BaseModel):
    id: int
    suggestions: str
    created_at: datetime

    class Config:
        from_attributes = True