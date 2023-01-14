from fastapi import APIRouter
from app.schemas.task import TaskOut

router = APIRouter()

@router.get('/tasks', response_model=list[TaskOut])
def get_tasks():
    return []
