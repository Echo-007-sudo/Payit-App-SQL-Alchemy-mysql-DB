from pydantic import BaseModel
from datetime import datetime
from typing import Optional

# --- Input Schemas ---

class UserCreate(BaseModel):
    """
    Schema for creating a new user (the request body).
    Password is required for creation.
    """
    username: str
    email: str
    password: str


class UserResponse(BaseModel):
    """
    Schema for returning user data (the response).
    NOTE: Never include the password or hashed_password in the response!
    """
    id: int
    username: str
    email: str
    created_at: datetime
    updated_at: datetime

    class Config:
        # Allows conversion from SQLAlchemy ORM models to Pydantic objects
        from_attributes = True 
