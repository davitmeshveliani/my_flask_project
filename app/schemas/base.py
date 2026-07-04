import re
from pydantic import BaseModel, field_validator

class BaseCleanModel(BaseModel):
    @field_validator('*', mode='before')
    @classmethod
    def clean_strings(cls, v):
        if isinstance(v, str):
            return re.sub(r'\s+', ' ', v.strip())
        return v