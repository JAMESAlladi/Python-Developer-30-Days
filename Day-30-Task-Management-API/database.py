"""SQLite storage for Day 30. Every task query includes its owner."""
import sqlite3
from contextlib import closing, contextmanager
from pathlib import Path

DB_PATH = Path(__file__).with_name("tasks.db")


@contextmanager
def connect():
    """Commit on success, roll back on error and always close the connection."""
    with closing(sqlite3.connect(DB_PATH)) as db:
        db.row_factory = sqlite3.Row
        db.execute("PRAGMA foreign_keys = ON")
        with db:
            yield db


def initialize():
    """Set up new databases and preserve tasks from the earlier exercise."""
    with connect() as db:
        db.execute("BEGIN IMMEDIATE")
        db.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL
            )
        """)
        db.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                completed INTEGER NOT NULL CHECK (completed IN (0, 1)),
                owner_id INTEGER NOT NULL REFERENCES users(id)
            )
        """)

        # Step 2 tasks have no verified owner. Leave those rows unassigned.
        columns = {row["name"] for row in db.execute("PRAGMA table_info(tasks)")}
        if "owner_id" not in columns:
            db.execute("ALTER TABLE tasks ADD COLUMN owner_id INTEGER REFERENCES users(id)")
        db.execute("CREATE INDEX IF NOT EXISTS tasks_owner ON tasks(owner_id, id)")


def create_user(username, password_hash):
    with connect() as db:
        cursor = db.execute(
            """INSERT INTO users (username, password_hash) VALUES (?, ?)
               ON CONFLICT(username) DO NOTHING""",
            (username, password_hash),
        )
        return cursor.rowcount == 1


def find_user(username):
    with connect() as db:
        return db.execute(
            "SELECT id, password_hash FROM users WHERE username = ?", (username,)
        ).fetchone()


def as_task(row):
    return {"id": row["id"], "title": row["title"], "completed": bool(row["completed"])}


def create_task(owner_id, title, completed):
    with connect() as db:
        cursor = db.execute(
            "INSERT INTO tasks (owner_id, title, completed) VALUES (?, ?, ?)",
            (owner_id, title, completed),
        )
        return {"id": cursor.lastrowid, "title": title, "completed": completed}


def list_tasks(owner_id):
    with connect() as db:
        rows = db.execute(
            "SELECT id, title, completed FROM tasks WHERE owner_id = ? ORDER BY id",
            (owner_id,),
        )
        return [as_task(row) for row in rows]


def get_task(owner_id, task_id):
    with connect() as db:
        row = db.execute(
            "SELECT id, title, completed FROM tasks WHERE owner_id = ? AND id = ?",
            (owner_id, task_id),
        ).fetchone()
        return as_task(row) if row else None


def update_task(owner_id, task_id, title, completed):
    with connect() as db:
        cursor = db.execute(
            "UPDATE tasks SET title = ?, completed = ? WHERE owner_id = ? AND id = ?",
            (title, completed, owner_id, task_id),
        )
        if cursor.rowcount == 0:
            return None
        return {"id": task_id, "title": title, "completed": completed}


def delete_task(owner_id, task_id):
    with connect() as db:
        cursor = db.execute(
            "DELETE FROM tasks WHERE owner_id = ? AND id = ?", (owner_id, task_id)
        )
        return cursor.rowcount == 1
