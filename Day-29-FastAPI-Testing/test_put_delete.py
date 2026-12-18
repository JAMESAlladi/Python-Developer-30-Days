# Day 29 - Testing PUT and DELETE Endpoints

import pytest
from fastapi import FastAPI, HTTPException, Response
from fastapi.testclient import TestClient
from pydantic import BaseModel, Field


# 1. Create student update model
class StudentUpdate(BaseModel):
    name: str = Field(min_length=1, max_length=100)


# 2. Create testing environment
@pytest.fixture
def client():

    app = FastAPI()

    students = {
        1: "James",
        2: "Alex"
    }

    # Check whether student exists
    def check_student(student_id):
        if student_id not in students:
            raise HTTPException(
                status_code=404,
                detail="Student not found"
            )

    # 3. GET endpoint
    @app.get("/students/{student_id}")
    def get_student(student_id: int):

        check_student(student_id)

        return {
            "id": student_id,
            "name": students[student_id]
        }

    # 4. PUT endpoint
    @app.put("/students/{student_id}")
    def update_student(student_id: int, data: StudentUpdate):

        check_student(student_id)

        students[student_id] = data.name

        return {
            "id": student_id,
            "name": data.name
        }

    # 5. DELETE endpoint
    @app.delete("/students/{student_id}", status_code=204)
    def delete_student(student_id: int):

        check_student(student_id)

        del students[student_id]

        return Response(status_code=204)

    with TestClient(app) as test_client:
        yield test_client


# Test 1 - Update existing student
def test_update_student(client):

    response = client.put(
        "/students/1",
        json={"name": "Jamie"}
    )

    assert response.status_code == 200

    assert response.json() == {
        "id": 1,
        "name": "Jamie"
    }

    # Verify updated record
    saved = client.get("/students/1")

    assert saved.status_code == 200
    assert saved.json()["name"] == "Jamie"


# Test 2 - Update non-existing student
def test_update_missing_student(client):

    response = client.put(
        "/students/99",
        json={"name": "Jamie"}
    )

    assert response.status_code == 404

    assert response.json() == {
        "detail": "Student not found"
    }


# Test 3 - Delete existing student
def test_delete_student(client):

    response = client.delete("/students/1")

    assert response.status_code == 204
    assert response.content == b""

    # Verify student was deleted
    assert client.get("/students/1").status_code == 404

    # Verify other students remain unchanged
    assert client.get("/students/2").json() == {
        "id": 2,
        "name": "Alex"
    }


# Test 4 - Delete non-existing student
def test_delete_missing_student(client):

    response = client.delete("/students/99")

    assert response.status_code == 404

    assert response.json() == {
        "detail": "Student not found"
    }
