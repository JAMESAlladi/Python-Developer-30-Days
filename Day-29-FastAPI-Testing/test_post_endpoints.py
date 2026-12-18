# Day 29 - Testing POST Endpoints

import pytest
from fastapi import FastAPI, HTTPException
from fastapi.testclient import TestClient
from pydantic import BaseModel, Field


# 1. Create student data model
class Student(BaseModel):
    id: int = Field(gt=0)
    name: str = Field(min_length=1, max_length=100)


# 2. Create independent testing environment
@pytest.fixture
def client():

    app = FastAPI()
    students = {}

    # 3. Create POST endpoint
    @app.post("/students", status_code=201)
    def create_student(student: Student):

        # Check duplicate student ID
        if student.id in students:
            raise HTTPException(
                status_code=409,
                detail="Student ID already exists"
            )

        students[student.id] = student

        return student

    with TestClient(app) as test_client:
        yield test_client


# Test 1 - Create a new student
def test_create_student(client):

    data = {
        "id": 1,
        "name": "James"
    }

    response = client.post("/students", json=data)

    assert response.status_code == 201
    assert response.json() == data


# Test 2 - Duplicate student ID
def test_duplicate_id(client):

    first = client.post(
        "/students",
        json={"id": 1, "name": "James"}
    )

    assert first.status_code == 201

    response = client.post(
        "/students",
        json={"id": 1, "name": "Alex"}
    )

    assert response.status_code == 409

    assert response.json() == {
        "detail": "Student ID already exists"
    }


# Test 3 - Missing student name
def test_missing_name(client):

    response = client.post(
        "/students",
        json={"id": 2}
    )

    assert response.status_code == 422

    assert response.json()["detail"][0]["loc"] == [
        "body", "name"
    ]


# Test 4 - Invalid student ID
def test_invalid_id(client):

    response = client.post(
        "/students",
        json={"id": 0, "name": "Alex"}
    )

    assert response.status_code == 422

    assert response.json()["detail"][0]["loc"] == [
        "body", "id"
    ]
