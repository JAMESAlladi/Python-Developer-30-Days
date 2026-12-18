# Day 29 - FastAPI Testing with Pytest

from fastapi import FastAPI
from fastapi.testclient import TestClient

# 1. Create FastAPI application
app = FastAPI()


# 2. Create health check endpoint
@app.get("/health")
def health():
    return {"status": "ok"}


# 3. Create testing client
client = TestClient(app)


# 4. Test successful API response
def test_health():

    response = client.get("/health")

    # Verify status code
    assert response.status_code == 200

    # Verify response data
    assert response.json() == {"status": "ok"}


# 5. Test invalid endpoint
def test_missing_route():

    response = client.get("/missing")

    # Verify resource not found
    assert response.status_code == 404
