from fastapi import FastAPI, Path

app = FastAPI()

students = {
    1: {
        "name": "vikas",
        "age": 20,
        "class": "first-year"
    }
}

@app.get("/")
def index():
    return {"name": "first data"}

@app.get("/get-student/{student_id}")
def get_student(student_id: int = Path(..., description="The ID of the student you want to view")):
    return students[student_id]
    
    
