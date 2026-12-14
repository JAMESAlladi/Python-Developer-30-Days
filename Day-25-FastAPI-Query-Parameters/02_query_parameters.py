# Day 25 - FastAPI Query Parameters

from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "James", "course": "Python"},
    {"id": 2, "name": "John", "course": "Data Science"},
    {"id": 3, "name": "David", "course": "Full Stack"}
]

@app.get("/students")
def get_students(course: str = None):

    if course:
        filtered_students = [
            student for student in students
            if student["course"].lower() == course.lower()
        ]

        return {"students": filtered_students}

    return {"students": students}
