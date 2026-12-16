# Day 27 – FastAPI with SQLite Database

## Overview

Day 27 of my 30-Day Python Developer Challenge focuses on
integrating FastAPI with SQLite to build a REST API that
stores and retrieves student information.

## Learning Objectives

- Understand database integration with FastAPI.
- Connect Python applications to SQLite.
- Create database tables using SQL.
- Insert and retrieve student records.
- Validate incoming data using Pydantic.
- Understand database transactions.
- Build REST API endpoints.

## Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Programming language |
| FastAPI | Backend API development |
| SQLite | Database management |
| Pydantic | Data validation |
| Uvicorn | ASGI web server |
| SQL | Database operations |

## Project Structure

| File | Description |
|------|-------------|
| main.py | FastAPI application and database operations |
| requirements.txt | Required Python dependencies |
| README.md | Project documentation |
| students.db | Automatically generated database |

## 1. Database Connection

SQLite provides a lightweight relational database that
does not require a separate database server.

```python
import sqlite3

connection = sqlite3.connect("students.db")
```

## 2. Database Schema

The students table stores student information.

```sql
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL
);
```

## 3. API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /students | Add a new student |
| GET | /students | Retrieve all students |

## 4. Example POST Request

Endpoint

```http
POST /students
```

Request body

```json
{
    "name": "James"
}
```

Expected response for the first student

```json
{
    "id": 1,
    "name": "James"
}
```

## 5. Example GET Request

Endpoint

```http
GET /students
```

Example response

```json
[
    {
        "id": 1,
        "name": "James"
    },
    {
        "id": 2,
        "name": "John"
    }
]
```

## 6. Installation

Open a terminal inside the project folder and install
the required dependencies.

```bash
python3 -m pip install -r requirements.txt
```

## 7. Run the Application

```bash
python3 -m uvicorn main:app --reload
```

Open the interactive API documentation in your browser.

http://127.0.0.1:8000/docs

## 8. HTTP Status Codes

| Status Code | Meaning |
|-------------|---------|
| 200 | Successful request |
| 201 | Student created successfully |
| 422 | Validation error |
| 500 | Internal server error |

## 9. Key Concepts

### Database Persistence

Student records remain available after restarting the
application because SQLite stores data in a database file.

### Data Validation

Pydantic validates student names before insertion.
Names must contain between 1 and 100 characters.

### Parameterized Queries

Parameterized SQL queries separate user input from SQL
statements and help prevent SQL injection.

### Database Transactions

The commit() method saves database changes permanently.

### Connection Management

Database connections are closed after each operation
to release resources.

## 10. Future Improvements

- Update student information using PUT.
- Delete student records using DELETE.
- Retrieve students by ID.
- Add authentication and authorization.
- Implement automated API testing.
- Add exception handling.
- Integrate SQLAlchemy ORM.

## What I Learned

- Connecting FastAPI with SQLite.
- Creating database-driven REST APIs.
- Performing create and read operations.
- Handling JSON requests and responses.
- Validating user input.
- Managing database connections.
- Understanding persistent data storage.

## Next Topic

Day 28 – Authentication and Authorization

## Author

James Alladi

GitHub: https://github.com/JAMESAlladi

## Challenge

30 Days of Python Developer Learning
