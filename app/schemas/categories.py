from pydantic import ConfigDict
from .base import BaseCleanModel

class CategoryBase(BaseCleanModel):
    name: str

class CategoryCreate(CategoryBase):
    pass

class CategoryRead(CategoryBase):
    id: int
    model_config = ConfigDict(from_attributes=True)