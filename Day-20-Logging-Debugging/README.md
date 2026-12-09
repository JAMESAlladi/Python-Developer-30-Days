# Day 20 – Python Logging and Debugging

## Overview
Today I learned about Python Logging and Debugging.

Logging helps developers record application events, warnings, and errors. Debugging helps identify and fix problems in Python programs.

## Topics Covered

### 1. Python Logging Basics
- Importing the logging module
- Configuring logging
- Displaying log messages
- Understanding logging formats

### 2. Logging Levels
- `DEBUG`
- `INFO`
- `WARNING`
- `ERROR`
- `CRITICAL`

### 3. Logging to a File
- Saving logs into external files
- Using the `filename` parameter
- Configuring log levels
- Understanding log formats

### 4. Exception Logging
- Handling exceptions using `try` and `except`
- Using `logging.exception()`
- Recording error messages
- Understanding exception tracebacks

### 5. Python Debugging
- Understanding debugging
- Importing the `pdb` module
- Using `pdb.set_trace()`
- Inspecting variables
- Executing code step by step

## Files in This Folder

| File | Description |
|---|---|
| `01_logging_basics.py` | Introduction to logging |
| `02_logging_levels.py` | Different logging levels |
| `03_logging_to_file.py` | Saving logs into files |
| `04_exception_logging.py` | Recording exceptions |
| `05_debugging_practice.py` | Python debugging practice |

## Important Commands

Install Python logging dependencies: No installation required; `logging` is built into Python.

Start the Python debugger:

```python
import pdb
pdb.set_trace()
```

Common debugger commands:

- `n` – Next line
- `s` – Step into a function
- `c` – Continue execution
- `p` – Print a variable
- `q` – Quit debugger

## Key Learning
- Logging helps monitor application behaviour.
- Different logging levels represent different message priorities.
- Exception logging helps investigate errors.
- Debugging helps locate and fix programming mistakes.

## Progress

**Day 20 completed – Python Logging and Debugging.**

Continuing my 30-Day Python Developer Challenge.
