# schema.py
from sqlmodel import SQLModel
from typing import Optional
from pydantic import field_validator

# CREATE SCHEMA
class StudentCreate(SQLModel):
    name: str
    age: int
    department: str

    @field_validator("age")
    def validate_age(cls, value):
        if value < 18:
            raise ValueError("Age must be at least 18.")
        return value

    @field_validator("name")
    def validate_name(cls, value):
        if not value.strip():
            raise ValueError("Name cannot be empty.")
        return value

    @field_validator("department")
    def validate_department(cls, value):
        allowed = ["CS", "IT", "ENTC", "MECH"]
        if value not in allowed:
            raise ValueError(f"Department must be one of {allowed}")
        return value


# UPDATE SCHEMA
class StudentUpdate(SQLModel):
    name: Optional[str] = None
    age: Optional[int] = None
    department: Optional[str] = None

    @field_validator("age")
    def validate_age(cls, value):
        if value is not None and value < 18:
            raise ValueError("Age must be at least 18.")
        return value


# READ SCHEMA (response)
class StudentRead(SQLModel):
    id: int
    name: str
    age: int
    department: str
