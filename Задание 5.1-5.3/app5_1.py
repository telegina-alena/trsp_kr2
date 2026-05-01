from fastapi import FastAPI, HTTPException, Response, Cookie
from pydantic import BaseModel
from itsdangerous import URLSafeSerializer, BadSignature
from typing import Optional
import uuid
import time

main = FastAPI()
SECRET_KEY = "student_fastapi_coursework_2026"
signer = URLSafeSerializer(SECRET_KEY)

class LoginData(BaseModel):
    username: str
    password: str

@main.post("/login")
def login(data: LoginData, response: Response):
    if data.username != "user123" or data.password != "password123":
        raise HTTPException(status_code=401, detail={"message": "Unauthorized"})

    user_id = str(uuid.uuid4())
    current_time = int(time.time())
    payload = f"{user_id}_{current_time}"
    token = signer.dumps(payload)

    response.set_cookie(
        key="session_token",
        value=token,
        httponly=True,
        secure=False,
        max_age=300,
        samesite="lax"
    )
    return {"message": "Успешный вход"}

@main.get("/profile")
@main.get("/user")
def get_profile(
    response: Response,
    cookie_token: Optional[str] = Cookie(None, alias="session_token")
):
    if not cookie_token:
        raise HTTPException(status_code=401, detail={"message": "Unauthorized"})

    try:
        decoded_payload = signer.loads(cookie_token)
        user_id, ts_str = decoded_payload.split("_")
        last_active = float(ts_str)
        now = time.time()
        diff = now - last_active

        if diff > 300:
            raise HTTPException(status_code=401, detail={"message": "Session expired"})
        elif diff >= 180:
            new_ts = int(time.time())
            new_payload = f"{user_id}_{new_ts}"
            new_token = signer.dumps(new_payload)
            response.set_cookie(
                key="session_token", value=new_token, httponly=True, secure=False, max_age=300
            )
            return {"user_id": user_id, "profile": {"role": "student", "status": "active"}, "session": "renewed"}
        else:
            return {"user_id": user_id, "profile": {"role": "student", "status": "active"}, "session": "ok"}
    except BadSignature:
        raise HTTPException(status_code=401, detail={"message": "Invalid session"})