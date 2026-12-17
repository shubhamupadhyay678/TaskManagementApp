from src.task.dtos import TaskSchema
from sqlalchemy.orm import Session 
from src.task.models import TaskModel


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

