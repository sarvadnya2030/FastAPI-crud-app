# models.py
from sqlmodel import SQLModel, Field
from typing import Optional

# -----------------------
# DATABASE TABLE MODEL
# -----------------------
class Student(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    age: int
    department: str

# -----------------------
# PYDANTIC CREATE MODEL
# (Used for POST requests)
# -----------------------
class StudentCreate(SQLModel):
    name: str
    age: int
    department: str

# -----------------------
# PYDANTIC UPDATE MODEL
# (Used for PUT requests, ALL optional → partial update OK)
# -----------------------
class StudentUpdate(SQLModel):
    name: Optional[str] = None
    age: Optional[int] = None
    department: Optional[str] = None

# -----------------------
# PYDANTIC READ MODEL
# (Used for GET responses)
# -----------------------
class StudentRead(SQLModel):
    id: int
    name: str
    age: int
    department: str
