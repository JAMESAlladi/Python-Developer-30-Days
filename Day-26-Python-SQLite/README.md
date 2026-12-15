# Day 26 - Python SQLite Database

## Overview

Day 26 of my 30-Day Python Developer Challenge
focuses on database management using Python
and SQLite.

SQLite is a lightweight, serverless, relational
database that allows developers to store, retrieve,
update, and delete structured data.

## Topics Covered

- Introduction to SQLite
- Python database connectivity
- Creating database tables
- Inserting single and multiple records
- Reading and filtering records
- Updating existing records
- Deleting records
- Parameterized SQL queries
- Database transactions

## Project Structure

Day-26-Python-SQLite/
    01_sqlite_basics.py
    02_create_table.py
    03_insert_records.py
    04_read_records.py
    05_update_delete.py
    README.md

## File Descriptions

| File | Description |
|------|-------------|
| 01_sqlite_basics.py | Database connection |
| 02_create_table.py | Creating student tables |
| 03_insert_records.py | Inserting student records |
| 04_read_records.py | Reading and filtering data |
| 05_update_delete.py | Updating and deleting data |

## CRUD Operations

CRUD represents the four fundamental database
operations.

| Operation | SQL Command |
|-----------|-------------|
| Create | INSERT |
| Read | SELECT |
| Update | UPDATE |
| Delete | DELETE |

## Database Schema

```sql
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER,
    course TEXT
);
```

## Technologies Used

- Python 3
- SQLite
- sqlite3 module
- SQL
- GitHub

## Key Concepts

### Database Connection

The connect() method establishes a connection
between Python and an SQLite database.

### Cursor

A cursor executes SQL statements and retrieves
database records.

### Parameterized Queries

Parameterized queries separate SQL instructions
from user-provided values and help prevent
SQL injection attacks.

### Transactions

The commit() method permanently saves database
changes. The rollback() method can undo
uncommitted changes.

## Real-World Applications

- Student management systems
- Employee management systems
- Inventory management
- Expense tracking applications
- Backend web development
- Task management applications

## Execution Order

When using a Python environment, execute the
Python files in numerical order from the same
working directory.

The students.db file will be generated
automatically.

Repeated execution of the insertion script
may create duplicate records.

No external Python packages are required.

## Learning Outcomes

- Understand relational database fundamentals.
- Connect Python applications to SQLite.
- Perform CRUD operations using SQL.
- Write parameterized database queries.
- Understand database transaction management.
- Develop database-driven Python applications.

## Progress Checklist

- [x] Database connection example
- [x] Table creation example
- [x] Record insertion example
- [x] Record retrieval example
- [x] Update and delete example
- [x] Project documentation
- [ ] Code execution and testing

## Next Topic

Day 27 - FastAPI Database Integration

## Author

James Alladi

30-Day Python Developer Challenge
