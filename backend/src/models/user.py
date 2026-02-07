from sqlmodel import SQLModel, Field
from pydantic import BaseModel, validator
from typing import Optional
from datetime import datetime
import uuid

# User model for database following data model specification
class User(SQLModel, table=True):
    __tablename__ = "users"

    user_id: str = Field(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    email: str = Field(sa_column_kwargs={"unique": True})
    username: str = Field(min_length=3, max_length=50)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    last_login: Optional[datetime] = Field(default=None)

    @validator('email')
    def validate_email(cls, v):
        if '@' not in v:
            raise ValueError('Invalid email format')
        return v

    @validator('username')
    def validate_username_length(cls, v):
        if len(v) < 3 or len(v) > 50:
            raise ValueError('Username must be between 3 and 50 characters')
        return v


class UserCreate(SQLModel):
    email: str
    username: str


class UserRead(SQLModel):
    user_id: str
    email: str
    username: str
    created_at: datetime
    last_login: Optional[datetime]


class UserUpdate(SQLModel):
    email: Optional[str] = None
    username: Optional[str] = None
    last_login: Optional[datetime] = None