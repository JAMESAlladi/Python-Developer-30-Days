# Day 24 - FastAPI POST Endpoints

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Define student data structure
class Student(BaseModel):
    id: int
    name: str
    course: str
    age: int


# Sample student database
students = []


# POST endpoint to create a student
@app.post("/students")
def create_student(student: Student):

    student_data = student.model_dump()

    students.append(student_data)

    return {
        "message": "Student created successfully",
        "student": student_data
    }


# GET endpoint to display students
@app.get("/students")
def get_students():

    return {
        "total_students": len(students),
        "students": students
    }
