from typing import Annotated

from todoapp.database import SessionLocal

from fastapi import Depends, HTTPException, Path, status, APIRouter
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from todoapp.schemas.schema import CreateUserRequest
import todoapp.models
from passlib.context import CryptContext

auth_router = APIRouter()
bcrypt_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


db_dependency = Annotated[Session, Depends(get_db)]


@auth_router.get("/auth", status_code=status.HTTP_200_OK)
async def get_all_users(db: db_dependency):
    return db.query(todoapp.models.Users).all()


@auth_router.get("/auth/{user_id}", status_code=status.HTTP_200_OK)
async def get_user(db: db_dependency, user_id: int = Path(gt=0)):
    user = db.query(todoapp.models.Users).filter(todoapp.models.Users.id == user_id).first()
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return user


@auth_router.post("/auth", status_code=status.HTTP_201_CREATED)
async def create_user(db: db_dependency, create_user_request: CreateUserRequest):
    create_user_model = todoapp.models.Users(
        email=create_user_request.email,
        user_name=create_user_request.username,
        first_name=create_user_request.fist_name,
        last_name=create_user_request.last_name,
        role=create_user_request.role,
        hashed_password=bcrypt_context.hash(create_user_request.password),
        is_active=True
    )
    db.add(create_user_model)
    db.commit()
