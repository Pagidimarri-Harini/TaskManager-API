from fastapi import APIRouter, Depends, HTTPException
from schemas import TaskResponse, TaskCreate
from database import get_db
from sqlalchemy.orm import Session
from models import TaskModel
from helpers import is_auth
from models import UserModel
task_router = APIRouter()

@task_router.post("/tasks", response_model=TaskResponse, status_code=201)
def create_task(task: TaskCreate, db: Session = Depends(get_db), user: UserModel = Depends(is_auth)):
    new_task = TaskModel(title=task.title, 
                         description = task.description,
                           is_completed = task.is_completed, user_id = user.id)
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return new_task

@task_router.get("/tasks", response_model=list[TaskResponse], status_code=200)
def get_tasks(db: Session = Depends(get_db), user: UserModel = Depends(is_auth)):
    tasks = db.query(TaskModel).filter(user.id == TaskModel.user_id).all()
    return tasks

@task_router.get("/tasks/{task_id}", response_model=TaskResponse, status_code=200)
def get_task(task_id: int, db: Session = Depends(get_db), user: UserModel = Depends(is_auth)):
    task = db.get(TaskModel, task_id)
    if task.user_id != user.id:
        raise HTTPException(status_code=403, detail="User access denied")
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

@task_router.put("/tasks/{task_id}", response_model=TaskResponse, status_code=201)
def update_task(task_id: int, updated_task: TaskCreate, db: Session = Depends(get_db), user: UserModel = Depends(is_auth)):
    task = db.get(TaskModel, task_id)
    if task.user_id != user.id:
        raise HTTPException(status_code=403, detail="User access denied")
    if task is None:
        raise HTTPException(404, detail= "Task not found")
    task.title = updated_task.title
    task.description = updated_task.description
    task.is_completed = updated_task.is_completed

    
    db.commit()
    db.refresh(task)

    return task

@task_router.delete("/tasks/{task_id}", status_code=200)
def delete_task(task_id: int, db: Session = Depends(get_db), user: UserModel = Depends(is_auth)):
    task = db.get(TaskModel, task_id)
    if task.user_id != user.id:
        raise HTTPException(status_code=403, detail="User access denied")
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    db.delete(task)
    db.commit()

    return {"message": "task deleted succesfully"} # if returned None use 204 status code


