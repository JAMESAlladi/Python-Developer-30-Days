# Day 30 - Task Management API

from itertools import count

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict, Field

# 1. Create FastAPI application
app = FastAPI(title="Task Management API")


# 2. Create task model
class Task(BaseModel):

    model_config = ConfigDict(
        str_strip_whitespace=True
    )

    title: str = Field(
        min_length=1,
        max_length=100
    )

    completed: bool = False


# 3. Temporary task storage
tasks = {}

# Generate unique task IDs
task_ids = count(1)


# 4. Check whether a task exists
def find_task(task_id: int):

    if task_id not in tasks:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return tasks[task_id]


# 5. Create a new task
@app.post("/tasks", status_code=201)
async def create_task(task: Task):

    task_id = next(task_ids)

    tasks[task_id] = {
        "id": task_id,
        **task.model_dump()
    }

    return tasks[task_id]


# 6. Retrieve all tasks
@app.get("/tasks")
async def list_tasks():

    return list(tasks.values())


# 7. Retrieve a task by ID
@app.get("/tasks/{task_id}")
async def get_task(task_id: int):

    return find_task(task_id)


# 8. Update an existing task
@app.put("/tasks/{task_id}")
async def update_task(task_id: int, task: Task):

    find_task(task_id)

    tasks[task_id] = {
        "id": task_id,
        **task.model_dump()
    }

    return tasks[task_id]


# 9. Delete a task
@app.delete("/tasks/{task_id}")
async def delete_task(task_id: int):

    find_task(task_id)

    del tasks[task_id]

    return {
        "message": "Task deleted"
    }
