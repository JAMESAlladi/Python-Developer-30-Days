# Day 29 - API Input Validation Testing

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel, ConfigDict, Field

# 1. Create FastAPI application
app = FastAPI()


# 2. Create student validation model
class Student(BaseModel):

    model_config = ConfigDict(str_strip_whitespace=True)

    id: int = Field(gt=0, strict=True)

    name: str = Field(
        min_length=1,
        max_length=100
    )


# 3. Create validation endpoint
@app.post("/students/validate")
def validate_student(student: Student):
    return student


# 4. Create testing client
client = TestClient(app)


# Test 1 - Valid student information
@pytest.mark.parametrize("name, expected", [
    ("A", "A"),
    ("A" * 100, "A" * 100),
    ("  James  ", "James"),
])
def test_valid_student(name, expected):

    data = {
        "id": 1,
        "name": name
    }

    response = client.post(
        "/students/validate",
        json=data
    )

    assert response.status_code == 200

    assert response.json() == {
        "id": 1,
        "name": expected
    }


# Test 2 - Invalid student information
@pytest.mark.parametrize("data, field", [
    ({"name": "James"}, "id"),
    ({"id": 1}, "name"),
    ({"id": 0, "name": "James"}, "id"),
    ({"id": "1", "name": "James"}, "id"),
    ({"id": 1, "name": ""}, "name"),
    ({"id": 1, "name": "   "}, "name"),
    ({"id": 1, "name": "A" * 101}, "name"),
])
def test_invalid_student(data, field):

    response = client.post(
        "/students/validate",
        json=data
    )

    assert response.status_code == 422

    errors = response.json()["detail"]

    assert errors[0]["loc"] == ["body", field]
