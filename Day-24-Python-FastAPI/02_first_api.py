# Day 24 - Building Your First FastAPI

from fastapi import FastAPI

# Create FastAPI application
app = FastAPI(
    title="James First API",
    description="My first REST API using Python FastAPI",
    version="1.0.0"
)

# Root endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to James API",
        "status": "success"
    }


# Welcome endpoint
@app.get("/welcome")
def welcome():
    return {
        "message": "Hello! Welcome to my Python API"
    }


# Developer information endpoint
@app.get("/developer")
def developer():
    return {
        "name": "James",
        "role": "Python Developer",
        "skills": ["Python", "FastAPI", "SQL"]
    }


# Application information endpoint
@app.get("/info")
def application_info():
    return {
        "framework": "FastAPI",
        "language": "Python",
        "project": "Python Developer Challenge"
    }
