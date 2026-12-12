# Day 24 - FastAPI GET Endpoints

from fastapi import FastAPI

app = FastAPI()

# Sample student database
students = [
    {"id": 1, "name": "James", "course": "Python"},
    {"id": 2, "name": "John", "course": "Data Science"},
    {"id": 3, "name": "David", "course": "Full Stack"}
]

# GET all students
@app.get("/students")
def get_students():
    return {
        "students": students
    }

# GET student by ID
@app.get("/students/{student_id}")
def get_student(student_id: int):
    for student in students:
        if student["id"] == student_id:
            return student

    return {"message": "Student not found"}

# GET total student count
@app.get("/students/count")
def student_count():
    return {
        "total_students": len(students)
    }
