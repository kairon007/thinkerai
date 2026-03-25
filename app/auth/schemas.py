from datetime import datetime
from typing import Optional
from pydantic import BaseModel, EmailStr


# Auth Schemas
class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class TokenData(BaseModel):
    user_id: Optional[str] = None
    email: Optional[str] = None


class UserCreate(BaseModel):
    email: EmailStr
    password: str


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    id: str
    email: str
    subscription_tier: str
    queries_used_this_month: int
    billing_cycle_reset: datetime
    created_at: datetime
    is_active: bool

    class Config:
        from_attributes = True


class UserPublic(BaseModel):
    """Public user info (without sensitive data)."""
    id: str
    email: str
    subscription_tier: str
    queries_used_this_month: int
    billing_cycle_reset: datetime

    class Config:
        from_attributes = True
