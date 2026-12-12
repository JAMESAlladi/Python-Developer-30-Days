# Day 24 - Introduction to FastAPI

# What is FastAPI?
# FastAPI is a Python framework used to build REST APIs.

# 1. Import FastAPI
from fastapi import FastAPI

# 2. Create an application
app = FastAPI()

# 3. Create a welcome endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to my first FastAPI application!",
        "developer": "James",
        "day": 24
    }

# 4. Create an about endpoint
@app.get("/about")
def about():
    return {
        "name": "James",
        "role": "Python Developer",
        "technology": "FastAPI"
    }

# 5. Create a health endpoint
@app.get("/health")
def health_check():
    return {
        "status": "Application is running"
    }
