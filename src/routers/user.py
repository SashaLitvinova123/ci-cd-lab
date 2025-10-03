from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Dict

router = APIRouter()

# Простое хранилище в памяти для демонстрации
users_db: Dict[int, dict] = {
    1: {"id": 1, "name": "John Doe", "email": "john@example.com"},
    2: {"id": 2, "name": "Jane Smith", "email": "jane@example.com"}
}


class UserCreate(BaseModel):
    name: str
    email: str


@router.get("/user/{user_id}")
def get_user(user_id: int):
    """Получить пользователя по ID"""
    if user_id not in users_db:
        raise HTTPException(status_code=404, detail="User not found")
    return users_db[user_id]


@router.post("/user", status_code=201)
def create_user(user: UserCreate):
    """Создать нового пользователя"""
    new_id = max(users_db.keys()) + 1 if users_db else 1
    new_user = {"id": new_id, "name": user.name, "email": user.email}
    users_db[new_id] = new_user
    return new_user


@router.delete("/user/{user_id}")
def delete_user(user_id: int):
    """Удалить пользователя по ID"""
    if user_id not in users_db:
        raise HTTPException(status_code=404, detail="User not found")

    deleted_user = users_db.pop(user_id)
    return {"message": "User deleted", "user": deleted_user}