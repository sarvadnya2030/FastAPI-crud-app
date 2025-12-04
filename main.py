# main.py
from typing import List
from fastapi import FastAPI, Depends, HTTPException
from sqlmodel import Session, select
from contextlib import asynccontextmanager

from db import create_db_and_tables, get_session
from models import Student
from schema import StudentCreate, StudentUpdate, StudentRead


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield


app = FastAPI(title="Student Management API", lifespan=lifespan)


@app.get("/", tags=["health"])
def home():
    return {"message": "Student API is running"}


@app.get("/students/all", response_model=List[StudentRead], tags=["students"])
def get_students(session: Session = Depends(get_session)):
    return session.exec(select(Student)).all()


@app.post("/students", response_model=StudentRead, tags=["students"])
def create_student(student: StudentCreate, session: Session = Depends(get_session)):
    new_student = Student(**student.model_dump())
    session.add(new_student)
    session.commit()
    session.refresh(new_student)
    return new_student


@app.get("/student/{student_id}", response_model=StudentRead, tags=["students"])
def get_student(student_id: int, session: Session = Depends(get_session)):
    student = session.get(Student, student_id)
    if not student:
        raise HTTPException(404, "Student not found")
    return student


@app.put("/student/update/{student_id}", response_model=StudentRead, tags=["students"])
def update_student(student_id: int, updated_student: StudentUpdate, session: Session = Depends(get_session)):
    student = session.get(Student, student_id)
    if not student:
        raise HTTPException(404, "Student not found")

    changes = updated_student.model_dump(exclude_unset=True)
    for key, value in changes.items():
        setattr(student, key, value)

    session.add(student)
    session.commit()
    session.refresh(student)
    return student


@app.delete("/student/delete/{student_id}", tags=["students"])
def delete_student(student_id: int, session: Session = Depends(get_session)):
    student = session.get(Student, student_id)
    if not student:
        raise HTTPException(404, "Student not found")

    session.delete(student)
    session.commit()
    return {"ok": True, "message": f"Student {student_id} deleted"}
