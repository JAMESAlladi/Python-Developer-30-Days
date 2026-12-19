# Task Management API

**Day 30 of [Python Developer in 30 Days](https://github.com/JAMESAlladi/Python-Developer-30-Days)** · FastAPI · SQLite · Pydantic · Argon2 · Pytest

Register an account, create a task and mark it complete. Tasks survive restarts, and each account has its own list. If another user requests your task by ID, the API returns the same `404` response it would give for a missing task.

[Run locally](#run-locally) · [Try the API](#try-the-api) · [Endpoints](#endpoints) · [Architecture](#architecture) · [Tests](#tests)

## Run locally

Use Python 3.11 or newer for this walkthrough. On macOS or Linux, open a terminal and run the commands below. If you prefer the GitHub website, choose **Code → Download ZIP** on the repository home page, extract the archive and open a terminal in `Day-30-Task-Management-API`. Start at the `python3 -m venv` line if you already have that folder open.

```bash
git clone https://github.com/JAMESAlladi/Python-Developer-30-Days.git
cd Python-Developer-30-Days/Day-30-Task-Management-API
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m uvicorn main:app --host 127.0.0.1 --reload
```

Open [Swagger UI](http://127.0.0.1:8000/docs) in your browser. The application creates `tasks.db` in this folder at startup. Press **Ctrl+C** in the terminal to stop the server.

> **Local practice only.** Use fictional credentials. HTTP Basic sends credentials with each authenticated request. Keep this demo on your own computer and use [HTTPS](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Authentication) for any network deployment.

## Try the API

In Swagger UI, expand a route, click **Try it out**, enter the requested values and click **Execute**.

### 1. Register and sign in

Use **POST /register** with a new demo account.

```json
{
  "username": "james_demo",
  "password": "fictional study example 47"
}
```

A successful registration returns `201` and `{"username":"james_demo"}`. Click **Authorize**, enter the same username and password, then confirm. Swagger UI will send [HTTP Basic credentials](https://fastapi.tiangolo.com/advanced/security/http-basic-auth/) with each task request. There is no separate login endpoint.

### 2. Create a task

Send this body to **POST /tasks**.

```json
{
  "title": "Write my project README"
}
```

An example `201 Created` response is shown below. Use the ID from your own response in the remaining steps.

```json
{
  "id": 1,
  "title": "Write my project README",
  "completed": false
}
```

### 3. Mark it complete

Choose **PUT /tasks/{task_id}**, enter your task ID and send both fields. Omitting `completed` resets it to `false`.

```json
{
  "title": "Write my project README",
  "completed": true
}
```

Run **GET /tasks**. The saved task should now show `"completed": true`.

### 4. Check privacy and delete the task

Click **Authorize** and then **Logout**. Register a second demo account and authorize as that user. **GET /tasks** should return `[]`, and **GET /tasks/{task_id}** with the task ID you saved in step 2 should return `404`.

Switch back to the first account and run **DELETE /tasks/{task_id}**. Expect `200` with `{"message":"Task deleted"}`. A second lookup should return `404`.

## Endpoints

All task routes require HTTP Basic credentials. Registration is public.

| Method | Path | Success | Result |
| --- | --- | --- | --- |
| POST | `/register` | 201 | Create an account and return its username |
| POST | `/tasks` | 201 | Create a task for the signed-in user |
| GET | `/tasks` | 200 | List that user's tasks in ID order |
| GET | `/tasks/{task_id}` | 200 | Retrieve one task |
| PUT | `/tasks/{task_id}` | 200 | Replace the title and completion status |
| DELETE | `/tasks/{task_id}` | 200 | Delete a task and return a confirmation |

### Input rules

- **Username** · 3–32 letters from A–Z, digits, dots, underscores or hyphens. The app trims surrounding spaces and stores the name in lowercase.
- **Password** · 15–128 printable ASCII characters, with at least one character other than a space. Registration stores an [Argon2 hash](https://argon2-cffi.readthedocs.io/en/stable/api.html).
- **Task title** · 1–100 characters after trimming surrounding whitespace.
- **Completion** · A boolean that defaults to `false`. The server assigns the task ID and derives ownership from the authenticated account.

### Common errors

| Status | Meaning | What to check |
| --- | --- | --- |
| 401 | Missing or invalid credentials | Use **Authorize** with the registered account. |
| 404 | Task missing or owned by another account | Check the ID against your own task list. |
| 409 | Username taken | Sign in to the existing account or choose another name. |
| 422 | Invalid input | Check the request fields, lengths and task ID format. |

## Architecture

```mermaid
flowchart TD
    C["Swagger UI or test client"] --> F["FastAPI"]
    F -->|Register| R["Check username and hash password"]
    F -->|Task request| A{"Valid credentials?"}
    R --> U[("SQLite users")]
    U -->|Stored hash| A
    A -->|No| X["401 Unauthorized"]
    A -->|Yes| T["Task handler with user ID"]
    T -->|Filter by owner| D[("SQLite tasks")]
    D -->|Result| V["Return response or 404"]
```

Authentication identifies the account. Authorization happens in the database queries. For example, a task lookup checks both IDs in a single query.

```sql
SELECT id, title, completed
FROM tasks
WHERE owner_id = ? AND id = ?
```

### Database schema

One user can own many tasks. SQLite stores both tables in `tasks.db`.

| Table | Column | Type | Purpose |
| --- | --- | --- | --- |
| `users` | `id` | INTEGER | Generated primary key |
| `users` | `username` | TEXT | Required, unique account name |
| `users` | `password_hash` | TEXT | Required encoded Argon2 hash |
| `tasks` | `id` | INTEGER | Generated primary key |
| `tasks` | `title` | TEXT | Required task description |
| `tasks` | `completed` | INTEGER | 0 for pending, 1 for complete |
| `tasks` | `owner_id` | INTEGER | References `users.id` and is required in new databases |

**Upgrading an earlier database** · On startup, the app adds `owner_id` if the original table lacks it. Existing rows remain in SQLite with a null owner. They stay hidden from every account because the app cannot establish who created them. The `tasks_owner` index covers `(owner_id, id)`.

### Project files

| File | Responsibility |
| --- | --- |
| [main.py](main.py) | Starts the app, initializes SQLite and defines the five task routes |
| [authentication.py](authentication.py) | Registers users and checks HTTP Basic credentials |
| [models.py](models.py) | Validates task requests and defines the response shape |
| [database.py](database.py) | Creates tables, upgrades old databases and runs parameterized queries |
| [test_main.py](test_main.py) | Exercises the API with temporary SQLite databases |
| [requirements.txt](requirements.txt) | Lists runtime and test dependencies |
| [.gitignore](.gitignore) | Excludes databases, virtual environments, local settings and caches |

## Tests

From the Day 30 folder, activate the virtual environment and run the suite. The test client starts the app in process, so the development server can be stopped.

```bash
python -m pytest -v test_main.py
```

Each test uses Pytest's `tmp_path` fixture. It redirects the database path before the application starts, so the tests leave your local `tasks.db` untouched.

<details>
<summary><strong>All 16 test cases</strong></summary>

| # | Scenario | Expected behavior |
| ---: | --- | --- |
| 1 | Register an account | Return 201 and only the username. |
| 2 | Register the same username with different case and spaces | Return 409 and keep the original password working. |
| 3 | Submit a short password | Return 422. |
| 4 | Omit credentials | Return 401 and request HTTP Basic authentication. |
| 5 | Enter an incorrect password | Return 401. |
| 6 | Create a task with surrounding spaces | Trim the title, generate a positive ID and default to pending. |
| 7 | List tasks and retrieve one by ID | Return the same saved task in both responses. |
| 8 | Submit a whitespace-only title | Return 422 and leave the list empty. |
| 9 | Check title length limits | Accept 100 characters and reject 101. |
| 10 | Update a task and read it again | Preserve the ID and save both changed fields. |
| 11 | Delete a task and read it again | Confirm deletion, then return 404 and an empty list. |
| 12 | Read, update or delete a missing task | Return 404 for each operation. |
| 13 | List or read another user's task | Exclude it from the list and return 404 for direct lookup. |
| 14 | Edit or delete another user's task | Return 404 and preserve the original record. |
| 15 | Restart the application | Retrieve the saved task after startup. |
| 16 | Upgrade a database without task owners | Preserve the old row and leave it unassigned. |

</details>

## What I learned

- How to separate request validation, authentication and database operations in a FastAPI project.
- How to enforce task ownership in SQL and verify it with two accounts.
- How to test persistence across restarts and preserve older records during a schema change.

## Possible improvements

- Add pagination and a completion filter for longer task lists.
- Add rate limiting and a password recovery flow before considering public use.
- Run the full test suite in GitHub Actions on each push.

Built by [James Alladi](https://github.com/JAMESAlladi) for the 30-day Python Developer Challenge.
