from fastapi import FastAPI
from database import Base, engine
from controllers.task_controller import task_router
from controllers.user_controller import user_router 


app = FastAPI(title = "Task Manager")

Base.metadata.create_all(bind=engine)

app.include_router(task_router)
app.include_router(user_router)

@app.get("/")
def home():
    return {"message": "Task Manager API is running"}