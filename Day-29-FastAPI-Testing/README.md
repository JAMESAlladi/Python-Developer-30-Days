# Day 29 – REST API Testing with FastAPI and Pytest

## Overview

Day 29 of my 30-Day Python Developer Challenge focuses on
automated REST API testing using FastAPI, Pytest,
Pydantic and HTTPX.

This project demonstrates how to test API endpoints,
validate request and response data, handle errors and
verify application behavior through automated tests.

The project contains 24 test cases across five Python files.

## Learning Objectives

- Understand REST API testing.
- Create automated tests using Pytest.
- Test GET, POST, PUT and DELETE endpoints.
- Validate HTTP response status codes.
- Validate JSON response data.
- Implement input validation using Pydantic.
- Handle invalid requests and missing resources.
- Understand Pytest fixtures.
- Implement parameterized testing.
- Build independent and reusable test cases.

## Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Programming language |
| FastAPI | REST API development |
| Pytest | Automated testing framework |
| Pydantic | Data validation |
| HTTPX | HTTP client functionality |
| TestClient | Simulate API requests |
| GitHub | Version control and documentation |

## Project Structure

| File | Description | Test Cases |
|------|-------------|-----------:|
| test_api.py | Basic API testing | 2 |
| test_get_endpoints.py | GET endpoint testing | 4 |
| test_post_endpoints.py | POST endpoint testing | 4 |
| test_put_delete.py | PUT and DELETE testing | 4 |
| test_validation.py | Input validation testing | 10 |
| requirements.txt | Project dependencies | - |
| README.md | Project documentation | - |
| **Total** | | **24** |

## 1. What is API Testing?

API testing is a software testing technique used to
verify the functionality, reliability and behavior
of application programming interfaces.

API testing helps developers identify problems in
backend applications before deployment.

### Benefits of API Testing

- Detect application errors early.
- Improve software reliability.
- Reduce repetitive manual testing.
- Validate application functionality.
- Improve backend development quality.
- Support continuous integration workflows.

## 2. What is FastAPI?

FastAPI is a Python framework used to build web APIs.

### Features

- Automatic API documentation.
- Request data validation.
- Python type hints.
- JSON request and response handling.
- Asynchronous programming support.
- Integration with Pydantic.

### Example

```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
def health():
    return {"status": "ok"}
```

Expected response:

```json
{
    "status": "ok"
}
```

## 3. What is Pytest?

Pytest is a Python testing framework used to write
and execute automated test cases.

### Features

- Simple test syntax.
- Automatic test discovery.
- Assertion support.
- Fixture support.
- Parameterized testing.
- Detailed failure reports.

### Example

```python
def add(a, b):
    return a + b


def test_add():
    assert add(10, 20) == 30
```

## 4. API Testing Architecture

```mermaid
flowchart TD
    A[Pytest Test Cases] --> B[FastAPI TestClient]
    B --> C[HTTP Request]
    C --> D[FastAPI Endpoint]
    D --> E{Valid Input?}
    E -->|Yes| F[Application Logic]
    E -->|No| G[Validation Error]
    F --> H[HTTP Response]
    G --> H
    H --> I[Pytest Assertions]
    I --> J{Expected Result?}
    J -->|Yes| K[Test Passed]
    J -->|No| L[Test Failed]
```

Each testing file defines its own example FastAPI
application and uses in-memory practice data.

## 5. REST API Methods

| HTTP Method | Operation | Description |
|-------------|-----------|-------------|
| GET | Read | Retrieve existing records |
| POST | Create | Create new records |
| PUT | Update | Replace existing resource data |
| DELETE | Delete | Remove existing records |

These operations are commonly known as CRUD operations.

## 6. Basic API Testing

File: `test_api.py`

This module verifies basic application availability
and missing endpoint behavior.

### Test Cases

| Test Case | Expected Status |
|-----------|-----------------|
| Health check endpoint | 200 |
| Missing endpoint | 404 |

### Example

```python
def test_health():

    response = client.get("/health")

    assert response.status_code == 200

    assert response.json() == {
        "status": "ok"
    }
```

## 7. GET Endpoint Testing

File: `test_get_endpoints.py`

GET requests retrieve information from an application.

### Test Cases

| Test Case | Endpoint | Status |
|-----------|----------|--------|
| Retrieve all students | /students | 200 |
| Retrieve specific student | /students/2 | 200 |
| Missing student | /students/99 | 404 |
| Invalid student ID | /students/abc | 422 |

### Expected Response

```json
[
    {
        "id": 1,
        "name": "James"
    },
    {
        "id": 2,
        "name": "Alex"
    }
]
```

### Concepts Practiced

- GET requests.
- Path parameters.
- JSON response validation.
- Missing resource handling.
- HTTP status verification.

## 8. POST Endpoint Testing

File: `test_post_endpoints.py`

POST requests create new resources.

### Example Request

```json
{
    "id": 1,
    "name": "James"
}
```

### Test Cases

| Test Case | Expected Status |
|-----------|-----------------|
| Create a new student | 201 |
| Duplicate student ID | 409 |
| Missing student name | 422 |
| Invalid student ID | 422 |

### Example Test

```python
def test_create_student(client):

    data = {
        "id": 1,
        "name": "James"
    }

    response = client.post(
        "/students",
        json=data
    )

    assert response.status_code == 201
    assert response.json() == data
```

## 9. PUT Endpoint Testing

File: `test_put_delete.py`

PUT requests update existing resources.

### Example Request

```json
{
    "name": "Jamie"
}
```

### Expected Response

```json
{
    "id": 1,
    "name": "Jamie"
}
```

### Test Cases

| Test Case | Expected Status |
|-----------|-----------------|
| Update existing student | 200 |
| Update missing student | 404 |

The tests also retrieve the updated record to verify
that the changes were saved in memory.

## 10. DELETE Endpoint Testing

File: `test_put_delete.py`

DELETE requests remove existing resources.

### Test Cases

| Test Case | Expected Status |
|-----------|-----------------|
| Delete existing student | 204 |
| Delete missing student | 404 |

### Example Test

```python
def test_delete_student(client):

    response = client.delete("/students/1")

    assert response.status_code == 204

    assert response.content == b""

    assert client.get(
        "/students/1"
    ).status_code == 404
```

The complete test also verifies that other student
records remain unchanged.

## 11. Input Validation Testing

File: `test_validation.py`

Pydantic validates incoming request data before
the endpoint processes it.

### Student Validation Model

```python
from pydantic import BaseModel, ConfigDict, Field

class Student(BaseModel):

    model_config = ConfigDict(
        str_strip_whitespace=True
    )

    id: int = Field(gt=0, strict=True)

    name: str = Field(
        min_length=1,
        max_length=100
    )
```

### Validation Rules

- Student ID must be a positive integer.
- Student ID is required.
- Student name is required.
- Student name must contain at least one character.
- Student name cannot exceed 100 characters.
- Surrounding whitespace is removed.
- Whitespace-only names are rejected.

### Validation Test Cases

| Test Case | Expected Status |
|-----------|-----------------|
| Single-character name | 200 |
| Maximum-length name | 200 |
| Name with surrounding spaces | 200 |
| Missing student ID | 422 |
| Missing student name | 422 |
| Zero student ID | 422 |
| String student ID | 422 |
| Empty name | 422 |
| Whitespace-only name | 422 |
| Name exceeding 100 characters | 422 |

## 12. HTTP Status Codes

| Status Code | Meaning | Example |
|-------------|---------|---------|
| 200 | OK | Successful request |
| 201 | Created | New student created |
| 204 | No Content | Successful deletion |
| 404 | Not Found | Student does not exist |
| 409 | Conflict | Duplicate student ID |
| 422 | Unprocessable Entity | Invalid request data |
| 500 | Internal Server Error | Unexpected server failure |

The current test suite covers the first six status codes.

## 13. Pytest Assertions

Assertions verify whether actual results match
expected results.

### Status Code Assertion

```python
assert response.status_code == 200
```

### JSON Response Assertion

```python
assert response.json()["name"] == "James"
```

### Empty Response Assertion

```python
assert response.content == b""
```

### Error Response Assertion

```python
assert response.json() == {
    "detail": "Student not found"
}
```

## 14. Pytest Fixtures

Fixtures prepare the resources required by test cases.

They help create independent testing environments
and reduce repeated setup code.

### Example

```python
import pytest

@pytest.fixture
def sample_student():

    return {
        "id": 1,
        "name": "James"
    }


def test_student(sample_student):

    assert sample_student["id"] == 1
```

### Benefits

- Reusable test setup.
- Independent test data.
- Reduced code duplication.
- Improved test maintainability.

## 15. Parameterized Testing

Parameterized testing allows a single test function
to execute multiple times with different input values.

### Example

```python
import pytest

@pytest.mark.parametrize("number, expected", [
    (2, 4),
    (3, 9),
    (4, 16),
])
def test_square(number, expected):

    assert number ** 2 == expected
```

In this project, parameterization generates ten
validation test cases from two test functions.

## 16. Installation

### Clone the Repository

```bash
git clone https://github.com/JAMESAlladi/Python-Developer-30-Days.git
```

### Navigate to the Project

```bash
cd Python-Developer-30-Days/Day-29-FastAPI-Testing
```

### Create a Virtual Environment

```bash
python3 -m venv venv
```

### Activate Virtual Environment

macOS and Linux

```bash
source venv/bin/activate
```

Windows PowerShell

```powershell
.\venv\Scripts\Activate.ps1
```

### Install Dependencies

```bash
python -m pip install -r requirements.txt
```

## 17. Project Dependencies

```text
fastapi>=0.115
pydantic>=2.0,<3
pytest>=8.0
httpx>=0.27
```

## 18. How to Run Tests

### Run All Tests

```bash
python -m pytest
```

### Run Tests with Detailed Output

```bash
python -m pytest -v
```

### Run Basic API Tests

```bash
python -m pytest test_api.py -v
```

### Run GET Endpoint Tests

```bash
python -m pytest test_get_endpoints.py -v
```

### Run POST Endpoint Tests

```bash
python -m pytest test_post_endpoints.py -v
```

### Run PUT and DELETE Tests

```bash
python -m pytest test_put_delete.py -v
```

### Run Validation Tests

```bash
python -m pytest test_validation.py -v
```

### Stop After the First Failure

```bash
python -m pytest -x
```

## 19. Test Suite Summary

| Testing Category | Test Cases |
|------------------|-----------:|
| Basic API Testing | 2 |
| GET Testing | 4 |
| POST Testing | 4 |
| PUT Testing | 2 |
| DELETE Testing | 2 |
| Input Validation | 10 |
| **Total** | **24** |

### Expected Successful Output

```text
collected 24 items

test_api.py ..
test_get_endpoints.py ....
test_post_endpoints.py ....
test_put_delete.py ....
test_validation.py ..........

24 passed
```

This is the expected result when all tests pass.
Actual execution results are pending verification.

## 20. Testing Best Practices

- Use descriptive test function names.
- Keep test cases independent.
- Test successful and unsuccessful requests.
- Verify response status codes.
- Validate response data.
- Test boundary conditions.
- Avoid unnecessary code duplication.
- Use fixtures for reusable setup.
- Keep test data separate from production data.
- Automate repetitive testing tasks.

## 21. Real-World Applications

API testing is widely used in:

- E-commerce platforms
- Banking applications
- Healthcare management systems
- Student management systems
- Mobile applications
- Machine learning APIs
- Microservices
- Cloud-based applications
- Backend development
- Continuous integration pipelines

## 22. Future Improvements

- Database integration testing.
- Authentication and authorization testing.
- JWT token validation.
- API performance testing.
- Integration with GitHub Actions.
- Automated testing reports.
- Code coverage analysis.
- Mocking external API requests.
- Docker-based testing environments.
- Continuous integration and deployment.

## 23. What I Learned

- Building REST APIs using FastAPI.
- Writing automated test cases with Pytest.
- Testing CRUD operations.
- Understanding HTTP status codes.
- Validating JSON request and response data.
- Implementing Pydantic validation.
- Handling application errors.
- Using fixtures and parameterized testing.
- Testing edge cases and boundary conditions.
- Understanding software quality assurance.

## 24. Project Limitations

The examples use in-memory data and separate FastAPI
applications for educational purposes.

Database persistence, authentication, deployment and
production-level performance testing are outside the
current implementation.

## 25. Next Topic

Day 30 – Final Project: Task Management REST API

The final project will combine Python programming,
FastAPI, database management and API testing.

## Author

James Alladi

GitHub: https://github.com/JAMESAlladi

## Learning Challenge

30 Days of Python Developer Learning

Day 29 of 30
