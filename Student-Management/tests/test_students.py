from fastapi.testclient import TestClient
from main import app
import jwt
from auth import SECRET_KEY

client = TestClient(app)


def test_home():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["message"] == "Welcome to home page "
def test_students_without_token():
    response=client.get("/students")
    assert response.status_code==401
def test_students_with_token():
    token=jwt.encode(
        {
            "user_id":1,
            "username":"testuser",
            "role":"user"
        },
        SECRET_KEY,
        algorithm="HS256"
    )
    response=client.get(
        "/students",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )
    assert response.status_code==200
def test_admin_with_normal_user():
    token=jwt.encode(
        {
            "user_id":1,
            "username":"testuser",
            "role":"user"
        },
        SECRET_KEY,
        algorithm="HS256"
    )
    response=client.get(
        "/admin",
        headers={
            "Authorization":f"Bearer {token}"
        }
    )
    assert response.status_code==403
def test_admin_with_admin_user():
    token=jwt.encode(
        {
            "user_id":1,
            "username":"adminuser",
            "role":"admin"
        },
        SECRET_KEY,
        algorithm="HS256"
    )
    response=client.get(
        "/admin",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )
    assert response.status_code==200
def test_get_students_data():
    token=jwt.encode(
        {
            "user_id":1,
            "username":"testuser",
            "role":"user"
        },
        SECRET_KEY,
        algorithm="HS256"
    )
    response=client.get(
        "/students",
        headers={
            "Authorization":f"Bearer {token}"
        }
    )
    assert response.status_code==200
    data=response.json()
    assert isinstance(data,list)
    if data:
        assert "name" in data[0]
        assert "age" in data[0]
        assert "course" in data[0]
def test_invalid_student():
    response=client.post(
        "/students",
        json={
            "name":"Test",
            "age":"wrong",
            "course":"MCA"
        }
    )
    assert response.status_code==422
def test_delete_nonexistet_student():
    response=client.delete("/students/999999")
    assert response.status_code==404