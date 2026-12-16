from datetime import datetime, timedelta, timezone
from typing import Annotated

import todoapp.models

from fastapi import APIRouter, Depends, HTTPException, Path, status
from fastapi.security import OAuth2PasswordRequestForm, OAuth2PasswordBearer
from jose import jwt
from opentelemetry.context import get_current
from passlib.context import CryptContext
from sqlalchemy.orm import Session

from todoapp.database import SessionLocal
from todoapp.schemas.schema import CreateUserRequest, Token

auth_router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


db_dependency = Annotated[Session, Depends(get_db)]

SECRET_KEY = "53a47d3a7313bdf4563c02dcd85c74e43925743ed6eb5f0b8d2937f1989dcce7"
ALGORITHM = "HS256"
bcrypt_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
oauth2_bearer = OAuth2PasswordBearer(tokenUrl="auth/token")


@auth_router.get("/auth/all-users", status_code=status.HTTP_200_OK)
async def get_all_users(db: db_dependency):
    return db.query(todoapp.models.model.Users).all()


@auth_router.get("/auth/{user_id}", status_code=status.HTTP_200_OK)
async def get_user(db: db_dependency, user_id: int = Path(gt=0)):
    user = db.query(todoapp.models.model.Users).filter(todoapp.models.model.Users.id == user_id).first()
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return user


@auth_router.post("/auth", status_code=status.HTTP_201_CREATED)
async def create_user(db: db_dependency, create_user_request: CreateUserRequest):
    create_user_model = todoapp.models.model.Users(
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


@auth_router.post("/token", response_model= Token, status_code=status.HTTP_201_CREATED)
async def login_for_access_token(form_data: Annotated[OAuth2PasswordRequestForm, Depends()],
                                 db: db_dependency):
    user = authenticate_user(form_data.username, form_data.password, db)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
        )
    token = create_access_token(user.user_name, user.id, timedelta(minutes=20))
    return {"access_token": token, "token_type": "bearer"}



def authenticate_user(username: str, password: str, db):
    user = db.query(todoapp.models.model.Users).filter(todoapp.models.model.Users.user_name == username).first()
    if not user:
        return False
    if not bcrypt_context.verify(password, user.hashed_password):
        return False
    return user

######################
## HELPER METHODS
######################


def create_access_token(username: str, user_id : int, expires_delta: timedelta | None = None):
    encode = {"sub": username, "id": user_id}

    if expires_delta:
        expires = datetime.now(timezone.utc) + expires_delta
    else:
        expires = datetime.now(timezone.utc) + timedelta(minutes=15)

    # 2. Include all claims directly in the dictionary
    to_encode = {
        "sub": username,
        "exp": expires
    }

    # 3. Encode and return
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)


async def get_current_user(token : Annotated[str, Depends(oauth2_bearer)]):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        user_id: int = payload.get("id")
        if username is None or user_id is None:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Could not validate credentials")
        return {"username" : username, "user_id" : user_id}
    except jwt.JWTError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Could not validate credentials")