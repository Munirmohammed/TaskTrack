from pydantic import BaseModel
from typing import Optional

class TaskCreate(BaseModel):
    title: str
    description: Optional[str] = None

class TaskOut(TaskCreate):
    id: int
    user_id: int
    class Config:
        orm_mode = True
