from fastapi import APIRouter
from todoapp.schemas.schema import CreateUserRequest
import todoapp.models

auth_router = APIRouter()

@auth_router.get("/auth")
async def create_user(create_user_request: CreateUserRequest):
    create_user_model = todoapp.models.Users(
        email=create_user_request.email,
        user_name=create_user_request.username,
        first_name=create_user_request.fist_name,
        last_name=create_user_request.last_name,
        role=create_user_request.role,
        hashed_password=create_user_request.password,
        is_active=True
    )
    return create_user_model