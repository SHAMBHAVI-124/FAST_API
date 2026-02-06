from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI()

students = []

class Student(BaseModel):
    name: str
    email: str
    age: int
    Roll_number: str
    Department: str

class StudentResponse(Student):
    id: int

@app.get("/")
def read_root():
    return {"Hello": "World"}

@app.get("/students", response_model=List[StudentResponse])
def read_students():
    return students

@app.post("/students", response_model=StudentResponse)
def create_student(student: Student):
    # Generate new ID
    new_id = 1 if not students else students[-1].id + 1
    # Create response object
    student_with_id = StudentResponse(id=new_id, **student.dict())
    students.append(student_with_id)
    return student_with_id

@app.get("/students/{id}", response_model=StudentResponse)
def read_student(id: int):
    for s in students:
        if s.id == id:
            return s
    raise HTTPException(status_code=404, detail="Student not found")

@app.put("/students/{id}", response_model=StudentResponse)
def update_student(id: int, student: Student):
    for i, s in enumerate(students):
        if s.id == id:
            updated_student = StudentResponse(id=id, **student.dict())
            students[i] = updated_student
            return updated_student
    raise HTTPException(status_code=404, detail="Student not found")

@app.delete("/students/{id}")
def delete_student(id: int):
    for i, s in enumerate(students):
        if s.id == id:
            del students[i]
            return {"message": "Student deleted successfully"}
    raise HTTPException(status_code=404, detail="Student not found")
