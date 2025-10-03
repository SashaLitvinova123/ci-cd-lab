import pytest
from fastapi.testclient import TestClient
from src.main import app

# Используем TestClient из fastapi вместо httpx
client = TestClient(app)


# Готовый тест из методички
def test_get_existed_user():
    """Тест на получение существующего пользователя"""
    response = client.get("/user/1")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 1
    assert "name" in data


# Реализованные тесты:
def test_get_not_existed_user():
    """Тест на получение несуществующего пользователя"""
    response = client.get("/user/999")  # Несуществующий ID
    assert response.status_code == 404


def test_create_user():
    """Тест на создание пользователя"""
    user_data = {"name": "Test User", "email": "test@example.com"}
    response = client.post("/user", json=user_data)
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "Test User"
    assert data["email"] == "test@example.com"
    assert "id" in data


def test_delete_existed_user():
    """Тест на удаление существующего пользователя"""
    # Сначала создаем пользователя для удаления
    user_data = {"name": "To Delete", "email": "delete@example.com"}
    create_response = client.post("/user", json=user_data)
    user_id = create_response.json()["id"]

    # Затем удаляем его
    delete_response = client.delete(f"/user/{user_id}")
    assert delete_response.status_code == 200


def test_delete_not_existed_user():
    """Тест на удаление несуществующего пользователя"""
    response = client.delete("/user/999")  # Несуществующий ID
    assert response.status_code == 404