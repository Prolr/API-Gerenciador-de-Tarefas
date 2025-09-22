from typing import Optional
from pydantic import BaseModel, Field
from datetime import datetime


class TaskBase(BaseModel):
    nome: str
    prazo: Optional[datetime]
    responsavel: str


class TaskCreate(TaskBase):
    pass


class TaskUpdate(TaskBase):
    pass


class TaskInDbBase(TaskBase):
    id: int


class Task(TaskInDbBase):
    pass
