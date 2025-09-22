from fastapi import APIRouter

from api.api_v1.endpoints import task

api_router = APIRouter()

api_router.include_router(task.router, prefix="/tasks", tags=["tasks"])
