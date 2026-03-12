"""Pydantic models used for request and response validation."""

from pydantic import BaseModel, EmailStr


class UserRegister(BaseModel):
    name: str
    email: EmailStr
    password: str


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class VoteRequest(BaseModel):
    candidate_id: str
