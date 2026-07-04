import re
from typing import Annotated, Optional, List
from pydantic import BaseModel, ConfigDict, StringConstraints, field_validator

QuestionText = Annotated[str, StringConstraints(strip_whitespace=True, min_length=5, max_length=100)]

class CategoryRead(BaseModel):
    id: int
    name: str
    model_config = ConfigDict(from_attributes=True)

class QuestionBase(BaseModel):
    text: QuestionText

    @field_validator('text', mode='before')
    @classmethod
    def clean_text(cls, v: str) -> str:
        if isinstance(v, str):
            return re.sub(r'\s+', ' ', v.strip())
        return v

class QuestionCreate(QuestionBase):
    category_id: Optional[int] = None

class QuestionUpdate(BaseModel):
    text: Optional[QuestionText] = None
    category_id: Optional[int] = None

    @field_validator('text', mode='before')
    @classmethod
    def clean_text(cls, v: Optional[str]) -> Optional[str]:
        if v and isinstance(v, str):
            return re.sub(r'\s+', ' ', v.strip())
        return v

class QuestionResponse(QuestionBase):
    id: int
    category_id: Optional[int] = None
    model_config = ConfigDict(from_attributes=True)

class QuestionListResponse(BaseModel):
    items: List[QuestionResponse]
    count: int

class QuestionDetailResponse(BaseModel):
    id: int
    text: str
    statistics: Optional[dict] = None


class QuestionRead(QuestionResponse):
    model_config = ConfigDict(from_attributes=True)