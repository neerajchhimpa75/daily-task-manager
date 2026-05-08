from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from database import SessionLocal, engine, Base
from models import Task

try:
    Base.metadata.create_all(bind=engine)
    print("Database connected successfully")
except Exception as e:
    print("Database connection skipped:", e)

app = FastAPI()

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# CREATE TASK
@app.post("/tasks")
def create_task(task: dict):

    db = SessionLocal()

    new_task = Task(
        title=task["title"]
    )

    db.add(new_task)
    db.commit()
    db.refresh(new_task)

    return new_task

# GET TASKS
@app.get("/tasks")
def get_tasks():

    db = SessionLocal()

    tasks = db.query(Task).all()

    return tasks

# COMPLETE TASK
@app.put("/tasks/{task_id}")
def complete_task(task_id: int):

    db = SessionLocal()

    task = db.query(Task).filter(Task.id == task_id).first()

    if task:
        task.completed = True
        db.commit()

    return {"message": "Task completed"}

# DELETE TASK
@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):

    db = SessionLocal()

    task = db.query(Task).filter(Task.id == task_id).first()

    if task:
        db.delete(task)
        db.commit()

    return {"message": "Task deleted"}