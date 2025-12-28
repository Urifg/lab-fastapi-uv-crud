from typing import Annotated
from fastapi import APIRouter, Depends, FastAPI

from core.configuration import Settings, get_settings

app = FastAPI()

app_router = APIRouter(prefix='/api/v1')

# Add module routers in here

##

app.include_router(app_router)