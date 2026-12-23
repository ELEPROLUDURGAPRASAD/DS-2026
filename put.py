from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()
students = []

class Student(BaseModel):
    name: str
    age: int
    course: str

@app.post("/student")
def add_student(student: Student):
    students.append(student)
    return {"message": "Student added successfully", "student": student}

@app.get("/student")
def get_students():
    return students

@app.put("/student/{student_id}")
def update_student(student_id: int, student: Student):
    if student_id < 0 or student_id >= len(students):
        raise HTTPException(status_code=404, detail="Student not found")
    students[student_id] = student
    return {"message": "Student updated successfully", "student": student}
#uvicorn main:app --reload
# post- Invoke-RestMethod -Uri http://127.0.0.1:8000/student -Method Post -ContentType "application/json" -Body '{"name": "prasad", "age": 20, "course": "cse"}'
#put-Invoke-RestMethod -Uri http://127.0.0.1:8000/student/0 -Method Put -ContentType "application/json" -Body '{"name": "durga prasad", "age": 21, "course": "data science"}'
#get-Invoke-RestMethod -Uri http://127.0.0.1:8000/student -Method Get