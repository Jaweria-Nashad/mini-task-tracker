from fastapi.testclient import TestClient
from main import create_app

def client_for(tmp_path):
    return TestClient(create_app(str(tmp_path / "test.db")))

def test_create_task(tmp_path):
    client = client_for(tmp_path)
    response = client.post("/tasks", json={"title": "Learn FastAPI"})
    assert response.status_code == 201
    assert response.json()["title"] == "Learn FastAPI"
    assert response.json()["status"] == "open"

def test_list_tasks(tmp_path):
    client = client_for(tmp_path)
    client.post("/tasks", json={"title": "Write tests"})
    response = client.get("/tasks")
    assert response.status_code == 200
    assert len(response.json()) == 1

def test_update_task(tmp_path):
    client = client_for(tmp_path)
    task = client.post("/tasks", json={"title": "Submit homework"}).json()
    response = client.patch(f"/tasks/{task['id']}", json={"status": "done"})
    assert response.status_code == 200
    assert response.json()["status"] == "done"

def test_reject_short_title(tmp_path):
    client = client_for(tmp_path)
    response = client.post("/tasks", json={"title": "ab"})
    assert response.status_code == 422
