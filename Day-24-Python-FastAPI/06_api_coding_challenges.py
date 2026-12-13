from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

class Todo(BaseModel):
    title: str
    completed: bool = False

todos: dict[int, Todo] = {}
next_id = 1

@app.get("/todos")
def list_todos():
    return [{"id": todo_id, **todo.model_dump()} for todo_id, todo in todos.items()]

@app.post("/todos", status_code=201)
def create_todo(todo: Todo):
    global next_id
    todo_id = next_id
    todos[todo_id] = todo
    next_id += 1
    return {"id": todo_id, **todo.model_dump()}

@app.put("/todos/{todo_id}")
def update_todo(todo_id: int, updated_todo: Todo):
    if todo_id not in todos:
        raise HTTPException(status_code=404, detail="Todo not found")

    todos[todo_id] = updated_todo
    return {"id": todo_id, **updated_todo.model_dump()}

@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int):
    if todo_id not in todos:
        raise HTTPException(status_code=404, detail="Todo not found")

    deleted_todo = todos.pop(todo_id)
    return {"id": todo_id, **deleted_todo.model_dump()}
