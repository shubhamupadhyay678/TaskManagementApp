from src.task.dtos import TaskSchema
from sqlalchemy.orm import Session 
from src.task.models import TaskModel
from fastapi import HTTPException


def create_tasks(body:TaskSchema, db:Session):
    print(body.model_dump())

    data = body.model_dump()
    new_task = TaskModel(
        title = data["title"], 
        decriptions = data["decriptions"], 
        is_completed = data['is_completed']
        )

    db.add(new_task)
    db.commit()
    db.refresh(new_task)

    return {"status": "Task Created sucessfully!", "data": new_task}



# get all data 
def get_task(db:Session):
    tasks = db.query(TaskModel).all()
    return {"status":"all tasks", "getTask": tasks}


# get specific data

def get_one_task(task_id:int, db:Session):
    one_task = db.query(TaskModel).get(task_id)
    if not one_task: 
        return HTTPException(404, detail="task id is Incorrect")
    return {
        "status": "Task Fetched Successfully!",
        "data": one_task
    }

# update task and manage
def update_task(body:TaskSchema, task_id: int, db: Session):
    one_task = db.query(TaskModel).get(task_id)
    if not one_task: 
            return HTTPException(404, detail="task id is Incorrect")
    
    one_task.title = body.title
    one_task.decriptions = body.decriptions
    one_task.is_completed = body.is_completed

    db.add(one_task)
    db.commit()
    db.refresh(one_task)

    return {
            "status": "Task updated Successfully!",
            "data": one_task
        }

# delete task and manage

def delete_task(task_id: int, db: Session):
    one_task = db.query(TaskModel).get(task_id)
    if not one_task: 
        return HTTPException(404, detail="task id is Incorrect")
    
    db.delete(one_task)
    db.commit()
    db.refresh(one_task)

    return {
            "status": "Task delete Successfully!",
            "data": one_task
        }