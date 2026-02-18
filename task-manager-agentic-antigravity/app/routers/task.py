from typing import List
from fastapi import APIRouter, HTTPException, status
from app.schemas.task import TaskCreate, TaskUpdate, TaskResponse
from app.services.task_service import task_service

router = APIRouter(prefix="/tasks", tags=["tasks"])

@router.get("/", response_model=List[TaskResponse])
async def read_tasks():
    return await task_service.get_all()

@router.post("/", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
async def create_task(task: TaskCreate):
    return await task_service.create(task)

@router.get("/{task_id}", response_model=TaskResponse)
async def read_task(task_id: int):
    task = await task_service.get_by_id(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

@router.put("/{task_id}", response_model=TaskResponse)
async def update_task(task_id: int, task: TaskUpdate):
    updated_task = await task_service.update(task_id, task)
    if not updated_task:
        raise HTTPException(status_code=404, detail="Task not found")
    return updated_task

@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_task(task_id: int):
    success = await task_service.delete(task_id)
    if not success:
        raise HTTPException(status_code=404, detail="Task not found")
    return None