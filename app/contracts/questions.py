from pydantic import BaseModel, ConfigDict
from app.models import Statistics
from app.schemas import *
from app.schemas.questions import CategoryRead

class QuestionCreateRequest(QuestionCreate):
    pass

class QuestionUpdateRequest(QuestionUpdate):
    pass

class QuestionResponse(QuestionRead):
    category: CategoryRead | None = None

class QuestionDetailResponse(QuestionRead):
    statistics: StatisticsRead | None = None
    category: CategoryRead | None = None

class QuestionListResponse(BaseModel):
    items: list[QuestionResponse]
    count: int