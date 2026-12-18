# Day 29 - Testing GET Endpoints

from fastapi import FastAPI, HTTPException
from fastapi.testclient import TestClient

# 1. Create FastAPI application
app = FastAPI()

# 2. Sample student database
students = [
    {"id": 1, "name": "James"},
    {"id": 2, "name": "Alex"},
]


# 3. Retrieve all students
@app.get("/students")
def get_students():
    return students


# 4. Retrieve student by ID
@app.get("/students/{student_id}")
def get_student(student_id: int):

    for student in students:
        if student["id"] == student_id:
            return student

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )


# 5. Create testing client
client = TestClient(app)


# Test 1 - Retrieve all students
def test_list_students():

    response = client.get("/students")

    assert response.status_code == 200

    assert response.json() == [
        {"id": 1, "name": "James"},
        {"id": 2, "name": "Alex"},
    ]


# Test 2 - Retrieve a specific student
def test_get_one_student():

    response = client.get("/students/2")

    assert response.status_code == 200

    assert response.json() == {
        "id": 2,
        "name": "Alex"
    }


# Test 3 - Student not found
def test_missing_student():

    response = client.get("/students/99")

    assert response.status_code == 404

    assert response.json() == {
        "detail": "Student not found"
    }


# Test 4 - Invalid student ID
def test_invalid_id():

    response = client.get("/students/abc")

    assert response.status_code == 422
