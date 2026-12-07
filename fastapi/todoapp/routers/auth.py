from passlib.handlers.bcrypt import bcrypt

from fastapi import APIRouter
from todoapp.schemas.schema import CreateUserRequest
import todoapp.models
from passlib.context import CryptContext

auth_router = APIRouter()
bcrypt_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

@auth_router.post("/auth")
async def create_user(create_user_request: CreateUserRequest):
    create_user_model = todoapp.models.Users(
        email=create_user_request.email,
        user_name=create_user_request.username,
        first_name=create_user_request.fist_name,
        last_name=create_user_request.last_name,
        role=create_user_request.role,
        hashed_password=bcrypt_context.hash(create_user_request.password),
        is_active=True
    )
    return create_user_model