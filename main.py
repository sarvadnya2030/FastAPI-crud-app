# main.py
from typing import List

from fastapi import FastAPI, Depends, HTTPException
from sqlmodel import Session, select

from db import create_db_and_tables, get_session
from models import Student, StudentCreate, StudentUpdate, StudentRead

app = FastAPI(title="Student Management API")

# Create DB and tables at startup (if not present)
@app.on_event("startup")
def on_startup():
    create_db_and_tables()

@app.get("/", tags=["health"])
def home():
    return {"message": "Student API is running"}

# --- READ: all students ---
@app.get("/students/all", response_model=List[StudentRead], tags=["students"])
def get_students(session: Session = Depends(get_session)):
    students = session.exec(select(Student)).all()
    return students

# --- CREATE: add a new student ---
@app.post("/students", response_model=StudentRead, tags=["students"])
def create_student(student: StudentCreate, session: Session = Depends(get_session)):
    
    # convert pydantic model → dict
    data = student.model_dump()

    # safety: if user tries to send id, ignore it
    data.pop("id", None)

    # create DB model instance
    new_student = Student(**data)
    
    session.add(new_student)
    session.commit()
    session.refresh(new_student)
    return new_student


# --- READ: single student by id ---
@app.get("/student/{student_id}", response_model=StudentRead, tags=["students"])
def get_student(student_id: int, session: Session = Depends(get_session)):
    student = session.get(Student, student_id)
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return student

# --- UPDATE: partial or full update ---
@app.put("/student/update/{student_id}", response_model=StudentRead, tags=["students"])
def update_student(student_id: int, updated_student: StudentUpdate, session: Session = Depends(get_session)):
    student = session.get(Student, student_id)
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    # model_dump(exclude_unset=True) returns only the fields provided by client.
    changes = updated_student.model_dump(exclude_unset=True)

    # Apply fields the client sent, do not allow id updates because id is not present in StudentUpdate.
    for key, value in changes.items():
        setattr(student, key, value)

    session.add(student)
    session.commit()
    session.refresh(student)
    return student

# --- DELETE: remove a student ---
@app.delete("/student/delete/{student_id}", tags=["students"])
def delete_student(student_id: int, session: Session = Depends(get_session)):
    student = session.get(Student, student_id)
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    session.delete(student)
    session.commit()
    return {"ok": True, "message": f"Student {student_id} deleted"}
