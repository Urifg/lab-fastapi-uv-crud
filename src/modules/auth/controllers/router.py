from typing import Annotated
from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordRequestForm

from src.core.security import login_endpoint
from src.modules.auth.controllers.dependencies import AuthServiceDep


auth_router = APIRouter(tags=["auth"])


@auth_router.post(login_endpoint)
async def login(
    form_data: Annotated[OAuth2PasswordRequestForm, Depends()],
    auth_service: AuthServiceDep,
):
    user_token = await auth_service.login(form_data.username, form_data.password)

    return {"access_token": user_token, "token_type": "bearer"}
