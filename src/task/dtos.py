from pydantic import BaseModel

class TaskSchema(BaseModel):
    title: str
    decriptions: str
    is_completed: bool