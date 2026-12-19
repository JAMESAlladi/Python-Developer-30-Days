
# Day 30 - Task Management API with SQLite

from fastapi import FastAPI, HTTPException

import database
from models import Task, TaskResponse

# Create FastAPI application
app = FastAPI(title="Task Management API")


# Handle missing tasks
def require_task(task):

    if task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return task


# 1. Create a new task
@app.post(
    "/tasks",
    status_code=201,
    response_model=TaskResponse
)
def create_task(task: Task):

    return database.create_task(
        task.title,
        task.completed
    )


# 2. Retrieve all tasks
@app.get(
    "/tasks",
    response_model=list[TaskResponse]
)
def list_tasks():

    return database.list_tasks()


# 3. Retrieve individual task
@app.get(
    "/tasks/{task_id}",
    response_model=TaskResponse
)
def get_task(task_id: int):

    return require_task(
        database.get_task(task_id)
    )


# 4. Update an existing task
@app.put(
    "/tasks/{task_id}",
    response_model=TaskResponse
)
def update_task(task_id: int, task: Task):

    updated = database.update_task(
        task_id,
        task.title,
        task.completed
    )

    return require_task(updated)


# 5. Delete an existing task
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
