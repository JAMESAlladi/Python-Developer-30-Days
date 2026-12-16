# Day 27 - FastAPI with SQLite Database

import sqlite3
from contextlib import closing
from pathlib import Path

from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()

DB_PATH = Path(__file__).with_name("students.db")


# Student data model
class Student(BaseModel):
    name: str = Field(min_length=1, max_length=100)


# Database connection
def connect():
    db = sqlite3.connect(DB_PATH)

    db.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL
        )
    """)

    return db


# Add a new student
@app.post("/students", status_code=201)
def add_student(student: Student):
    with closing(connect()) as db:
        cursor = db.execute(
            "INSERT INTO students (name) VALUES (?)",
            (student.name,)
        )

        db.commit()

        return {
            "id": cursor.lastrowid,
            "name": student.name
        }


# Retrieve all students
@app.get("/students")
def list_students():
    with closing(connect()) as db:

        rows = db.execute(
            "SELECT id, name FROM students ORDER BY id"
        )

        return [
            {"id": row[0], "name": row[1]}
            for row in rows
        ]
