from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field, EmailStr

students = [
    {"id": 1, "code": "SV001", "name": "Nguyen Van A", "email": "a@gmail.com", "age": 20},
    {"id": 2, "code": "SV002", "name": "Tran Thi B", "email": "b@gmail.com", "age": 22},
    {"id": 3, "code": "SV003", "name": "Le Van C", "email": "c@gmail.com", "age": 18}
]

app = FastAPI()

class StudentResponse(BaseModel):
    code: str = Field(..., examples=["SV001"])
    name: str = Field(..., examples=["Nguyen The Long"])
    email: EmailStr
    age: int = Field(..., gt=0, examples=[18])

@app.post("/students")
def add_student(student: StudentResponse):
    for s in students:
        if s["code"] == student.code:
            raise HTTPException(
                status_code=409,
                detail="Code not be duplicated"
            )
        
    students.append({
        "id": len(students) + 1,
        **student.model_dump()
    })

    return {
        "message": "Successfull",
        "data": student
    }

@app.get("/students")
def get_courses(
    keyword: str = Query(None),
    min_age: int = Query(None),
    max_age: int = Query(None)
):
    
    lst = students
    
    if keyword:
        keyword = keyword.lower()
        lst = [s for s in lst if keyword in s["name"].lower() or keyword in s["code"].lower() or keyword in s["email"]]
    
    if min_age:
        lst = [s for s in lst if s["age"] >= min_age]
    
    if max_age:
        lst = [s for s in lst if s["age"] <= max_age]

    return {
        "message": "Get successfully",
        "data": lst
    }


@app.get("/students/{student_id}")
def get_student_detail(student_id: int):

    for s in students:
        if s["id"] == student_id:
            return {
                "message": "Student detail",
                "data": s
            }

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )

@app.put("/students/{student_id}")
def update_student(student_id: int, student: StudentResponse):

    current_student = None

    for s in students:
        if s["id"] == student_id:
            current_student = s
            break

    if current_student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    for s in students:
        if s["code"] == student.code and s["id"] != student_id:
            raise HTTPException(
                status_code=409,
                detail="Code not be duplicated"
            )
        
    current_student.update(student.model_dump())

    return {
        "message": "Update successfully",
        "data": current_student
    }

@app.delete("/courses/{student_id}")
def delete_student(student_id: str):
    for s in students:
        if s["id"] == student_id:
            students.remove(s)
            return {
                "message": "Delete successfully"
            }

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )
