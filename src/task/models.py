from sqlalchemy import Boolean, Column, Integer, String
from src.utils.db import Base

class TaskModel(Base):
    __tablename__ = "user_task"

    id = Column(Integer, primary_key = True)
    title = Column(String)
    decriptions = Column(String)
    is_completed = Column(Boolean, default=False)