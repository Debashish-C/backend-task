from pydantic import BaseModel, EmailStr, Field


# Schema for Creating a User (Registration)
class UserCreate(BaseModel):
    name: str = Field(..., min_length=2)
    email: EmailStr
    password: str = Field(..., min_length=6)


# Schema for Login
class UserLogin(BaseModel):
    email: EmailStr
    password: str


# Response Model (Safe to send to client)
class UserResponse(BaseModel):
    id: str = Field(alias="_id")  # Will be converted to string from integer
    name: str
    email: EmailStr

    model_config = {
        "populate_by_name": True,  # allow alias _id
    }


# Optional Update Schema
class UserUpdate(BaseModel):
    name: str | None = None
    email: EmailStr | None = None
