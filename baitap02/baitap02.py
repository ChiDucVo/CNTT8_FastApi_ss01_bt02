from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "AN"},
    {"id": 2, "name": "Binh"},
    {"id": 3, "name": "Duong"},
]

@app.get("/students")
def get_student():
    return students