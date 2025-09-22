from crud.baseAsync import CRUDBase
from models.task_model import Task
from schemas.task_chema import TaskCreate, TaskUpdate


class CRUDItem(CRUDBase[Task, TaskCreate, TaskUpdate]):
    pass


task_crud = CRUDItem(Task)
