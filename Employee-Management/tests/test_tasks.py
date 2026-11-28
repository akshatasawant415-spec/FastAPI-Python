from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_app():
    response = client.get("/")
    assert response.status_code == 200
def test_task_flow():
    # Register
    register = client.post(
        "/register",
        json={
            "username": "pytestuser",
            "password": "password123"
        }
    )

    # Login
    login = client.post(
        "/login",
        json={
            "username": "pytestuser",
            "password": "password123"
        }
    )

    assert login.status_code == 200

    token = login.json()["access_token"]

    headers = {
        "Authorization": f"Bearer {token}"
    }

    # Create task
    create = client.post(
        "/tasks",
        json={
            "title": "Pytest Task",
            "description": "Testing CRUD",
        },
        headers=headers
    )

    assert create.status_code == 200

    task_id = create.json()["task_id"]

    # Get tasks
    get_tasks = client.get(
        "/tasks",
        headers=headers
    )

    assert get_tasks.status_code == 200

    # Get specific task
    get_task = client.get(
        f"/tasks/{task_id}",
        headers=headers
    )

    assert get_task.status_code == 200

    # Update
    update = client.put(
        f"/tasks/{task_id}",
        json={
            "title": "Updated Task",
            "description": "Updated description",
            "completed": True
        },
        headers=headers
    )

    assert update.status_code == 200

    # Delete
    delete = client.delete(
        f"/tasks/{task_id}",
        headers=headers
    )

    assert delete.status_code == 200