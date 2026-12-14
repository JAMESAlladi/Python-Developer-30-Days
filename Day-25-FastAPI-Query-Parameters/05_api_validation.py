# Day 25 - FastAPI API Validation

from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()


class Student(BaseModel):
    name: str = Field(min_length=2, max_length=50)
    age: int = Field(gt=0, lt=100)
    course: str = Field(min_length=3)


@app.post("/students")
def create_student(student: Student):

    return {
        "message": "Student registered successfully",
        "student": {
            "name": student.name,
            "age": student.age,
            "course": student.course
        }
    }
