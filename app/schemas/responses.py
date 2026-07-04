from typing import Annotated
from pydantic import Field, ConfigDict, BaseModel
from .base import BaseCleanModel

class ResponseBase(BaseCleanModel):
    question_id: Annotated[int, Field(gt=0)]
    is_agree: bool

class ResponseCreate(ResponseBase):
    pass

class ResponseUpdate(BaseModel):
    is_agree: bool | None = None

class ResponseRead(ResponseBase):
    id: int
    model_config = ConfigDict(from_attributes=True)