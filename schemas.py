from pydantic import BaseModel, Field
class AskRequest(BaseModel): question: str = Field(min_length=2, max_length=2000)
class SearchRequest(BaseModel): query: str = Field(min_length=2, max_length=1000); top_k: int = Field(default=4, ge=1, le=10)
class StudyPlanRequest(BaseModel): subject: str = Field(min_length=2, max_length=200); days: int = Field(ge=1, le=30)
