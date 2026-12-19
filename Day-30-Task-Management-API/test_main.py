"""Day 30 | FastAPI integration tests. Run with python -m pytest -v test_main.py."""

import sqlite3
from contextlib import closing, contextmanager
from unittest.mock import patch

from fastapi.testclient import TestClient

import database
from main import app


# Fictional credentials used only inside a temporary test database.
JAMES = ("james_demo", "blue notebook practice 47")
ALEX = ("alex_demo", "green pencil practice 82")


@contextmanager
def open_api(tmp_path):
    """Point the app at Pytest's temporary folder BEFORE startup creates tables."""
    with patch.object(database, "DB_PATH", tmp_path / "test.db"):
        with TestClient(app) as client:
            yield client


def register(client, account=JAMES):
    username, password = account
    return client.post("/register", json={"username": username, "password": password})


def create_task(client, title="Revise FastAPI"):
    """Create a practice user and a task, then return the saved task."""
    assert register(client).status_code == 201
    response = client.post("/tasks", auth=JAMES, json={"title": title})
    assert response.status_code == 201
    return response.json()


# Registration and sign-in

def test_register_returns_only_username(tmp_path):
    with open_api(tmp_path) as client:
        response = register(client)
        assert response.status_code == 201
        assert response.json() == {"username": JAMES[0]}


def test_duplicate_username_keeps_original_password(tmp_path):
    with open_api(tmp_path) as client:
        assert register(client).status_code == 201
        duplicate = register(client, (" JAMES_DEMO ", "a different example 32"))
        assert duplicate.status_code == 409
        assert client.get("/tasks", auth=JAMES).status_code == 200


def test_short_password_is_rejected(tmp_path):
    with open_api(tmp_path) as client:
        assert register(client, ("demo_user", "short")).status_code == 422


def test_missing_credentials(tmp_path):
    with open_api(tmp_path) as client:
        response = client.get("/tasks")
        assert response.status_code == 401
        assert response.headers["www-authenticate"] == "Basic"


def test_wrong_password(tmp_path):
    with open_api(tmp_path) as client:
        assert register(client).status_code == 201
        response = client.get("/tasks", auth=(JAMES[0], "incorrect demo password"))
        assert response.status_code == 401


# Creating, reading, updating and deleting tasks

def test_create_task_trims_title_and_defaults_to_pending(tmp_path):
    with open_api(tmp_path) as client:
        task = create_task(client, "  Revise FastAPI  ")
        assert task["id"] > 0
        assert task["title"] == "Revise FastAPI"
        assert task["completed"] is False


def test_list_and_read_task(tmp_path):
    with open_api(tmp_path) as client:
        task = create_task(client)
        listing = client.get("/tasks", auth=JAMES)
        assert listing.status_code == 200
        assert listing.json() == [task]
        result = client.get(f"/tasks/{task['id']}", auth=JAMES)
        assert result.status_code == 200
        assert result.json() == task


def test_blank_title(tmp_path):
    with open_api(tmp_path) as client:
        assert register(client).status_code == 201
        response = client.post("/tasks", auth=JAMES, json={"title": "   "})
        assert response.status_code == 422
        assert client.get("/tasks", auth=JAMES).json() == []


def test_title_length_limit(tmp_path):
    with open_api(tmp_path) as client:
        assert create_task(client, "A" * 100)["title"] == "A" * 100
        response = client.post("/tasks", auth=JAMES, json={"title": "A" * 101})
        assert response.status_code == 422


def test_update_and_read_back(tmp_path):
    with open_api(tmp_path) as client:
        task = create_task(client)
        path = f"/tasks/{task['id']}"
        changes = {"title": "Finish Day 30", "completed": True}
        response = client.put(path, auth=JAMES, json=changes)
        assert response.status_code == 200
        assert response.json() == {"id": task["id"], **changes}
        assert client.get(path, auth=JAMES).json() == response.json()


def test_delete_then_read(tmp_path):
    with open_api(tmp_path) as client:
        task = create_task(client)
        path = f"/tasks/{task['id']}"
        response = client.delete(path, auth=JAMES)
        assert response.status_code == 200
        assert response.json() == {"message": "Task deleted"}
        assert client.get(path, auth=JAMES).status_code == 404
        assert client.get("/tasks", auth=JAMES).json() == []


def test_missing_task(tmp_path):
    with open_api(tmp_path) as client:
        assert register(client).status_code == 201
        path = "/tasks/999"
        assert client.get(path, auth=JAMES).status_code == 404
        assert client.put(path, auth=JAMES, json={"title": "Missing"}).status_code == 404
        assert client.delete(path, auth=JAMES).status_code == 404


# Two accounts should never share task data.

def test_other_user_cannot_list_or_read_private_task(tmp_path):
    with open_api(tmp_path) as client:
        task = create_task(client)
        assert register(client, ALEX).status_code == 201
        listing = client.get("/tasks", auth=ALEX)
        assert listing.status_code == 200
        assert listing.json() == []
        response = client.get(f"/tasks/{task['id']}", auth=ALEX)
        assert response.status_code == 404
        assert response.json() == {"detail": "Task not found"}


def test_other_user_cannot_edit_or_delete_private_task(tmp_path):
    with open_api(tmp_path) as client:
        task = create_task(client)
        assert register(client, ALEX).status_code == 201
        path = f"/tasks/{task['id']}"
        update = client.put(path, auth=ALEX, json={"title": "Changed"})
        assert update.status_code == 404
        assert client.delete(path, auth=ALEX).status_code == 404
        assert client.get(path, auth=JAMES).json() == task


# Persistence and the upgrade from the earlier Day 30 schema

def test_task_survives_app_restart(tmp_path):
    with open_api(tmp_path) as client:
        task = create_task(client)

    # A second client starts the app again using this test's same database.
    with open_api(tmp_path) as restarted:
        response = restarted.get("/tasks", auth=JAMES)
        assert response.status_code == 200
        assert response.json() == [task]


def test_old_tasks_remain_unassigned(tmp_path):
    path = tmp_path / "test.db"
    with closing(sqlite3.connect(path)) as db:
        db.execute("""
            CREATE TABLE tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                completed INTEGER NOT NULL CHECK (completed IN (0, 1))
            )
        """)
        db.execute("INSERT INTO tasks (title, completed) VALUES (?, ?)", ("Old task", 0))
        db.commit()

    with open_api(tmp_path) as client:
        assert register(client).status_code == 201
        assert client.get("/tasks", auth=JAMES).json() == []
        assert client.get("/tasks/1", auth=JAMES).status_code == 404

    with closing(sqlite3.connect(path)) as db:
        row = db.execute("SELECT title, owner_id FROM tasks WHERE id = 1").fetchone()
        assert row == ("Old task", None)
