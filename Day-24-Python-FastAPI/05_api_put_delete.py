# Day 24 - FastAPI PUT and DELETE Endpoints

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

class StudentUpdate(BaseModel):
    name: str
    course: str

students = [
    {"id": 1, "name": "James", "course": "Python"},
    {"id": 2, "name": "John", "course": "Data Science"},
    {"id": 3, "name": "David", "course": "Full Stack"}
]

@app.put("/students/{student_id}")
def update_student(student_id: int, updated_student: StudentUpdate):
    for student in students:
        if student["id"] == student_id:
            student["name"] = updated_student.name
            student["course"] = updated_student.course

            return {
                "message": "Student updated successfully",
                "student": student
            }

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )

@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    for index, student in enumerate(students):
        if student["id"] == student_id:
            deleted_student = students.pop(index)

            return {
                "message": "Student deleted successfully",
                "student": deleted_student
            }

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )
