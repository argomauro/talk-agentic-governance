from datetime import datetime
from typing import List, Optional
from app.schemas.task import TaskCreate, TaskUpdate, TaskResponse

# In-memory database for demonstration purposes
tasks_db = []
id_counter = 1

class TaskService:
    async def get_all(self) -> List[TaskResponse]:
        return tasks_db

    async def get_by_id(self, task_id: int) -> Optional[TaskResponse]:
        for task in tasks_db:
            if task.id == task_id:
                return task
        return None

    async def create(self, task_in: TaskCreate) -> TaskResponse:
        global id_counter
        now = datetime.now()
        new_task = TaskResponse(
            id=id_counter,
            title=task_in.title,
            description=task_in.description,
            completed=task_in.completed,
            created_at=now,
            updated_at=now
        )
        tasks_db.append(new_task)
        id_counter += 1
        return new_task

    async def update(self, task_id: int, task_in: TaskUpdate) -> Optional[TaskResponse]:
        for i, task in enumerate(tasks_db):
            if task.id == task_id:
                update_data = task_in.model_dump(exclude_unset=True)
                updated_task = task.model_copy(update=update_data)
                updated_task.updated_at = datetime.now()
                tasks_db[i] = updated_task
                return updated_task
        return None

    async def delete(self, task_id: int) -> bool:
        global tasks_db
        initial_length = len(tasks_db)
        tasks_db = [t for t in tasks_db if t.id != task_id]
        return len(tasks_db) < initial_length

task_service = TaskService()
