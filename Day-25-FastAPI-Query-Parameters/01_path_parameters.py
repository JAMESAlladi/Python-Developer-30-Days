# Day 25 - FastAPI Path Parameters

from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome to Day 25 FastAPI"}

@app.get("/students/{student_id}")
def get_student(student_id: int):

    return {
        "student_id": student_id,
        "message": "Student details retrieved successfully"
    }

@app.get("/products/{product_id}")
def get_product(product_id: int):

    return {
        "product_id": product_id,
        "message": "Product details retrieved successfully"
    }
