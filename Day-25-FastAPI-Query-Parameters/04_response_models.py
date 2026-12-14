# Day 25 - FastAPI Response Models

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class StudentResponse(BaseModel):
    id: int
    name: str
    course: str
    message: str


@app.get("/students/{student_id}", response_model=StudentResponse)
def get_student(student_id: int):

    return {
        "id": student_id,
        "name": "James",
        "course": "Artificial Intelligence",
        "message": "Student details retrieved successfully"
    }


@app.get("/profile", response_model=StudentResponse)
def get_profile():

    return {
        "id": 1,
        "name": "James",
        "course": "Python",
        "message": "Profile retrieved successfully"
    }
