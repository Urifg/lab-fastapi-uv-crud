from http import HTTPStatus
from typing import Annotated
from uuid import UUID
from fastapi import APIRouter, Body, Path

from src.modules.users.controllers.dependencies import UserServiceDep
from src.modules.users.controllers.dtos.user_dto import (
    CreateUserBody,
    UpdateUserBody,
    UserDto,
)

users_router = APIRouter(prefix="/users", tags=["users"])


@users_router.get("/", response_model=list[UserDto])
async def get_all(users_service: UserServiceDep):
    return await users_service.get_all_users()


@users_router.post("/", status_code=HTTPStatus.CREATED, response_model=UserDto)
async def create_user(
    new_user: Annotated[CreateUserBody, Body()], users_service: UserServiceDep
):

    return await users_service.create_user(new_user)


@users_router.get("/{user_id}")
async def get_user_by_id(
    user_id: Annotated[UUID, Path()], users_service: UserServiceDep
):
    return await users_service.get_user_by(user_id)


@users_router.put("/{user_id}")
async def put_user(
    user_id: Annotated[UUID, Path()],
    user_body: Annotated[UpdateUserBody, Body()],
    users_service: UserServiceDep,
):
    return await users_service.update_user(user_id, user_body)


@users_router.delete("/{user_id}", status_code=HTTPStatus.NO_CONTENT)
async def delete_user(user_id: Annotated[UUID, Path()], users_service: UserServiceDep):
    return await users_service.delete_user(user_id)
