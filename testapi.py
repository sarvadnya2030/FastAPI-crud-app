from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_create_student():
    response = client.post("/students", json={
        "name": "John",
        "age": 20,
        "department": "CS"
    })
    assert response.status_code == 200
    assert response.json()["name"] == "John"

def test_get_students():
    response = client.get("/students/all")
    assert response.status_code == 200
