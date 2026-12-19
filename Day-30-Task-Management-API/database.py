# Day 30 - SQLite Database Integration

import sqlite3
from contextlib import closing, contextmanager
from pathlib import Path

# 1. Define database location
DB_PATH = Path(__file__).with_name("tasks.db")


# 2. Create database connection and table
@contextmanager
def connect():

    with closing(sqlite3.connect(DB_PATH)) as db:

        db.row_factory = sqlite3.Row

        with db:
            db.execute("""
                CREATE TABLE IF NOT EXISTS tasks (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    completed INTEGER NOT NULL
                    CHECK (completed IN (0, 1))
                )
            """)

            yield db


# 3. Convert database records into dictionaries
def as_task(row):

    return {
        "id": row["id"],
        "title": row["title"],
        "completed": bool(row["completed"])
    }


# 4. Create a new task
def create_task(title, completed):

    with connect() as db:

        cursor = db.execute(
            "INSERT INTO tasks (title, completed) VALUES (?, ?)",
            (title, completed)
        )

        return {
            "id": cursor.lastrowid,
            "title": title,
            "completed": completed
        }


# 5. Retrieve all tasks
def list_tasks():

    with connect() as db:

        rows = db.execute(
            "SELECT * FROM tasks ORDER BY id"
        )

        return [as_task(row) for row in rows]


# 6. Retrieve task by ID
def get_task(task_id):

    with connect() as db:

        row = db.execute(
            "SELECT * FROM tasks WHERE id = ?",
            (task_id,)
        ).fetchone()

        return as_task(row) if row else None


# 7. Update an existing task
def update_task(task_id, title, completed):

    with connect() as db:

        cursor = db.execute(
            "UPDATE tasks SET title = ?, completed = ? WHERE id = ?",
            (title, completed, task_id)
        )

        if cursor.rowcount == 0:
            return None

        return {
            "id": task_id,
            "title": title,
            "completed": completed
        }


# 8. Delete a task
def delete_task(task_id):

    with connect() as db:

        cursor = db.execute(
            "DELETE FROM tasks WHERE id = ?",
            (task_id,)
        )

        return cursor.rowcount == 1
