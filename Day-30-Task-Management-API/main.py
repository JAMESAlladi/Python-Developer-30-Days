
# Day 30 - Task Management API with SQLite

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict, Field

import database

app = FastAPI(title="Task Management API")


# Task validation model
class Task(BaseModel):

    model_config = ConfigDict(
        str_strip_whitespace=True
    )

    title: str = Field(
        min_length=1,
        max_length=100
    )

    completed: bool = False


# Handle missing tasks
def require_task(task):

    if task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return task


# Create task
@app.post("/tasks", status_code=201)
def create_task(task: Task):

    return database.create_task(
        task.title,
        task.completed
    )


# Retrieve all tasks
@app.get("/tasks")
def list_tasks():

    return database.list_tasks()


# Retrieve individual task
@app.get("/tasks/{task_id}")
def get_task(task_id: int):

    return require_task(
        database.get_task(task_id)
    )


# Update task
@app.put("/tasks/{task_id}")
def update_task(task_id: int, task: Task):

    updated = database.update_task(
        task_id,
        task.title,
        task.completed
    )

    return require_task(updated)


# Delete task
@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):

    if not database.delete_task(task_id):

        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return {
        "message": "Task deleted"
    }
