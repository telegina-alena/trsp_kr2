from fastapi import FastAPI, Header, Depends, Response
from pydantic import BaseModel, field_validator
from datetime import datetime
import re

main = FastAPI()

class CommonHeaders(BaseModel):
    user_agent: str = Header(..., alias="User-Agent")
    accept_language: str = Header(..., alias="Accept-Language")

    @field_validator("accept_language")
    @classmethod
    def validate_language_format(cls, v: str) -> str:
        if not re.match(r"^[a-zA-Z-]+(,[a-zA-Z-]+(;q=[0-9.]+)?)*$", v):
            raise ValueError("Неверный формат заголовка Accept-Language")
        return v

@main.get("/headers")
def get_headers(headers: CommonHeaders = Depends()):
    return {"User-Agent": headers.user_agent, "Accept-Language": headers.accept_language}

@main.get("/info")
def get_info(headers: CommonHeaders = Depends(), response: Response = None):
    response.headers["X-Server-Time"] = datetime.now().strftime("%Y-%m-%dT%H:%M:%S")
    return {
        "message": "Добро пожаловать! Ваши заголовки успешно обработаны.",
        "headers": {
            "User-Agent": headers.user_agent,
            "Accept-Language": headers.accept_language
        }
    }