"""Routes for user registration and login."""

from fastapi import APIRouter, HTTPException

from auth import create_access_token, hash_password, verify_password
from database import users_collection
from models import UserLogin, UserRegister

router = APIRouter()


@router.post("/register")
def register_user(user: UserRegister):
    """Register a new user if email is unique."""
    existing_user = users_collection.find_one({"email": user.email})
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")

    user_doc = {
        "name": user.name,
        "email": user.email,
        "password": hash_password(user.password),
        "has_voted": False,
    }
    users_collection.insert_one(user_doc)
    return {"message": "User registered successfully"}


@router.post("/login")
def login_user(user: UserLogin):
    """Authenticate user and return JWT token."""
    existing_user = users_collection.find_one({"email": user.email})
    if not existing_user or not verify_password(user.password, existing_user["password"]):
        raise HTTPException(status_code=401, detail="Invalid email or password")

    token = create_access_token(
        {
            "email": existing_user["email"],
            "user_id": str(existing_user["_id"]),
            "name": existing_user["name"],
        }
    )
    return {"access_token": token, "token_type": "bearer"}
