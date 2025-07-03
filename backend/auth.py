from fastapi import APIRouter, HTTPException
from passlib.context import CryptContext
from jose import jwt
from datetime import datetime, timedelta
from pydantic import BaseModel
import json
import os

router = APIRouter()

# ------------------ Constants ------------------
SECRET_KEY = "your-secret-key"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30
USERS_FILE = "users.json"

# ------------------ Password Context ------------------
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# ------------------ Request Models ------------------
class AuthRequest(BaseModel):
    username: str
    password: str

# ------------------ Utilities ------------------
def load_users():
    if not os.path.exists(USERS_FILE):
        return {}
    with open(USERS_FILE, "r") as f:
        return json.load(f)

def save_users(users):
    with open(USERS_FILE, "w") as f:
        json.dump(users, f, indent=4)

def create_access_token(data: dict, expires_delta=None):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=expires_delta or 15)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

# ------------------ Routes ------------------

@router.post("/signup")
def signup(payload: AuthRequest):
    users = load_users()
    if payload.username in users:
        raise HTTPException(status_code=400, detail="User already exists")

    hashed_pw = pwd_context.hash(payload.password)
    users[payload.username] = {
        "username": payload.username,
        "password": hashed_pw
    }
    save_users(users)
    return {"message": "User created successfully"}

@router.post("/login")
def login(payload: AuthRequest):
    users = load_users()
    user = users.get(payload.username)
    if not user or not pwd_context.verify(payload.password, user["password"]):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = create_access_token(
        data={"sub": user["username"]},
        expires_delta=ACCESS_TOKEN_EXPIRE_MINUTES
    )
    return {"access_token": token, "token_type": "bearer"}
