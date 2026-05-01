from fastapi import FastAPI
from pydantic import BaseModel, Field, EmailStr
from typing import Optional, List

class UserCreate(BaseModel):
    name: str = Field(..., description = "Имя пользователя (обязательно)")
    email: EmailStr = Field(..., description = "Emsil пользователя (обязательно)" )
    age: Optional[int] = Field(None, description = "Возраст (необязатльно, но должно быть выражено положительным числом)")
    is_subscriber: Optional[bool] = Field(False, description = "Подписка на рассылку (необязательно)")

main=FastAPI()

users = []

@main.post("/сreate_user")
async def create_user(user: UserCreate):
    users.append(user)
    return {
        "name": user.name,
        "email": user.email,
        "age": user.age,
        "is_subscriber": user.is_subscriber
    }

@main.get("/users", response_model=List[UserCreate])
async def get_users():
    return users