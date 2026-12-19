"""Day 30 Task Management API. Run locally with python -m uvicorn main:app."""
from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI, HTTPException

import database
from authentication import current_user_id, router
from models import Task, TaskResponse


@asynccontextmanager
async def lifespan(app: FastAPI):
    database.initialize()
    yield


app = FastAPI(title="Task Management API", lifespan=lifespan)
app.include_router(router)


def require_task(task):
    # Give the same reply for missing tasks and tasks owned by someone else.
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@app.post("/tasks", status_code=201, response_model=TaskResponse)
def create_task(task: Task, user_id: int = Depends(current_user_id)):
    return database.create_task(user_id, task.title, task.completed)


@app.get("/tasks", response_model=list[TaskResponse])
def list_tasks(user_id: int = Depends(current_user_id)):
    return database.list_tasks(user_id)


@app.get("/tasks/{task_id}", response_model=TaskResponse)
def get_task(task_id: int, user_id: int = Depends(current_user_id)):
    return require_task(database.get_task(user_id, task_id))


@app.put("/tasks/{task_id}", response_model=TaskResponse)
def update_task(task_id: int, task: Task, user_id: int = Depends(current_user_id)):
    updated = database.update_task(user_id, task_id, task.title, task.completed)
    return require_task(updated)


@app.delete("/tasks/{task_id}")
def delete_task(task_id: int, user_id: int = Depends(current_user_id)):
    if not database.delete_task(user_id, task_id):
        raise HTTPException(status_code=404, detail="Task not found")
    return {"message": "Task deleted"}

