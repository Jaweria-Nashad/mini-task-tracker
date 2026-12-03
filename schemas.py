from typing import Literal
from pydantic import BaseModel, Field

Priority = Literal["low", "medium", "high"]
Status = Literal["open", "in_progress", "done"]

class TaskCreate(BaseModel):
    title: str = Field(min_length=3, max_length=100)
    description: str = Field(default="", max_length=500)
    priority: Priority = "medium"

class TaskUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=3, max_length=100)
    description: str | None = Field(default=None, max_length=500)
    priority: Priority | None = None
    status: Status | None = None

class TaskResponse(BaseModel):
    id: int
    title: str
    description: str
    priority: Priority
    status: Status
    created_at: str
    updated_at: str
