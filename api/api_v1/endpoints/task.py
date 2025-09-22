from datetime import datetime
from typing import Any, List
import logging
import pytz
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from core.request import RequestClient
from crud.crud_task import task_crud
from schemas.task_chema import TaskInDbBase, TaskCreate, TaskUpdate
from api import deps
from sqlalchemy.ext.asyncio import AsyncSession


router = APIRouter()
logger = logging.getLogger(__name__)


@router.get("/get", response_model=List[TaskInDbBase])
async def read_tasks(
        db: Session = Depends(deps.get_db),
        skip: int = 0,
        limit: int = 100,
) -> Any:
    """
    Retrieve tasks.
    """
    logger.info("Consultando tasks")
    task_list = await task_crud.get_multi(db=db, skip=skip, limit=limit,)

    return task_list


@router.post("/post", response_model=TaskInDbBase)
async def create_task(
        *,
        db: Session = Depends(deps.get_db),
        task_in: TaskCreate,
) -> Any:
    """
    Create new task.
    """

    # task_in.prazo = task_in.prazo.astimezone(
    #     pytz.timezone("America/Sao_Paulo"))
    print(task_in.prazo, type(task_in.prazo))
    task = await task_crud.create(db=db, obj_in=task_in)
    return task


@router.delete(path="/{id}", response_model=TaskInDbBase)
async def delete_task(
        *,
        db: Session = Depends(deps.get_db),
        id: int,
) -> Any:
    """
    Delete an item.
    """
    task = await task_crud.get(db=db, id=id)
    if not task:
        raise HTTPException(status_code=404, detail="task not found")
    task = await task_crud.remove(db=db, id=id)
    return task


#  Buscar Tarefa Pelo ID

@router.get("/GetId/{id}", response_model=TaskInDbBase)
async def especific_tasks(
    *,
    db: AsyncSession = Depends(deps.get_db),

    id: int,
) -> Any:
    # """
    # Retrieve tasks.
    # """
    # logger.info("Consultando tasks")

    task = await task_crud.get(db=db, id=id)

    return task

# Editar Task Existente


@router.put("/PutId/{id}", response_model=TaskInDbBase)
async def especific_tasks(
    id: int,
    task_update: TaskUpdate,
    db: AsyncSession = Depends(deps.get_db)

) -> Any:
    # """
    # Retrieve tasks.
    # """
    # logger.info("Consultando tasks")

    task = await task_crud.get(db=db, id=id)

    up: TaskInDbBase = await task_crud.update(db=db, db_obj=task, obj_in=task_update)

    return up
