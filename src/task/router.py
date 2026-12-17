from fastapi import APIRouter, Depends
from src.task import controller
from src.task.dtos import TaskSchema
from src.utils.db import get_db

task_routes = APIRouter(prefix="/tasks")


@task_routes.post("/create")
def create_task(body:TaskSchema, db = Depends(get_db)): # dependency injection to getdb
    return controller.create_tasks(body, db)


# get all data
@task_routes.get("/all_task")
def get_all_tasks(db= Depends(get_db)):
    return controller.get_task(db)

# get one task
@task_routes.get("/")
def get_one_task(task_id: int, db = Depends()):
    return controller.get_one_task(task_id)

