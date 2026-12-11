# Day 23 – Python CRUD Operations

## 1. Overview

This project demonstrates how to implement CRUD (Create, Read, Update, Delete) operations using Python.

CRUD operations are fundamental to backend development, database management, and REST API development.

The project uses Python lists, dictionaries, and functions to manage student, employee, and product records.

## 2. Learning Objectives

By completing this project, I learned:

- Understand CRUD architecture.
- Create and manage records using Python.
- Retrieve individual and multiple records.
- Update existing records.
- Delete records safely.
- Work with lists and dictionaries.
- Implement reusable Python functions.
- Handle records that do not exist.
- Organize CRUD logic into separate modules.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python 3 | Programming language |
| Lists | Store multiple records |
| Dictionaries | Represent individual records |
| Functions | Implement CRUD operations |
| GitHub | Version control and project documentation |

## 4. Project Structure

```text
Day-23-Python-CRUD-APIs/
│
├── README.md
├── 01_crud_basics.py
├── 02_create_read_operations.py
├── 03_update_delete_operations.py
├── 04_crud_coding_challenges.py
└── 05_crud_practice_questions.py
```

## 5. CRUD Operations Explained

### CREATE
Adds new records to a collection.

Example:
```python
students.append({
    "id": 1,
    "name": "James",
    "course": "Python"
})
```

### READ
Retrieves and displays existing records.

Example:
```python
for student in students:
    print(student)
```

### UPDATE
Modifies existing record information.

Example:
```python
student["name"] = "James Alladi"
```

### DELETE
Removes an existing record.

Example:
```python
students.remove(student)
```

## 6. File Descriptions

| File | Description |
|---|---|
| `01_crud_basics.py` | Introduction to all four CRUD operations |
| `02_create_read_operations.py` | Creating and retrieving student records |
| `03_update_delete_operations.py` | Updating and deleting records |
| `04_crud_coding_challenges.py` | Product management challenges |
| `05_crud_practice_questions.py` | Employee management practice |

## 7. Sample Data

Example student record:

```python
{
    "id": 1,
    "name": "James",
    "course": "Python"
}
```

Example employee record:

```python
{
    "id": 1,
    "name": "James",
    "department": "IT"
}
```

## 8. Expected Learning Outcomes

After completing this project, I can:

- Build basic record management systems.
- Perform CRUD operations using Python.
- Write reusable functions for data management.
- Understand the foundation of backend application development.
- Prepare for implementing REST APIs.

## 9. Future Improvements

- Integrate SQLite or PostgreSQL.
- Build REST APIs using FastAPI.
- Add input validation.
- Implement exception handling.
- Add automated unit tests.
- Connect CRUD operations to a real database.
- Implement API authentication.

## 10. Conclusion

Day 23 helped me understand the fundamentals of CRUD operations and how Python manages application data.

These concepts provide a foundation for developing backend applications and REST APIs.

---

**Python Developer – 30 Days Challenge**

Day 23 | Topic: Python CRUD Operations

Repository: [Python-Developer-30-Days](https://github.com/JAMESAlladi/Python-Developer-30-Days)
