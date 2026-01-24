from typing import Annotated
from fastapi import APIRouter, Depends, FastAPI

from src.core.security import oauth2_scheme
from src.modules.users.controllers.router import users_router
from src.modules.teams.controllers.router import teams_router
from src.modules.auth.controllers.router import auth_router

app = FastAPI()

protected_router = APIRouter(dependencies=[Depends(oauth2_scheme)])

protected_router.include_router(users_router)
protected_router.include_router(teams_router)

app.include_router(auth_router)  # public
app.include_router(protected_router, prefix="/api/v1")
