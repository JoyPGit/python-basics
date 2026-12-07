from contextlib import asynccontextmanager
from typing import Annotated

from database import SessionLocal, engine
from fastapi import Depends, FastAPI, HTTPException, Path, status
import models
from models import Todos
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session


# --- LIFESPAN ---
def init_db():
    models.Base.metadata.create_all(bind=engine)


# The lifespan context manager is FastAPI's modern, recommended way to handle code
# that needs to run right when your application starts up and right when it shuts down.
# It replaces the older, deprecated @app.on_event("startup") and
# @app.on_event("shutdown") decorators.

# The yield pauses the setup function while your FastAPI application is running live,
# serving users, and handling requests.
# After yield (Shutdown Phase): when you stop your server (Ctrl + C),
# FastAPI resumes the function and executes
# anything placed underneath the yield.
@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()  # Runs on startup
    yield
    # Any shutdown cleanup would go below yield
    print("Server session closed", flush=True)  #


app = FastAPI(lifespan=lifespan)


# --- DEPENDENCY ---
def init_db():
    models.Base.metadata.create_all(bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
        print("Database session closed for this request")  # prints when a request finishes
    finally:
        db.close()


db_dependency = Annotated[Session, Depends(get_db)]


# --- PYDANTIC SCHEMA ---
class TodoRequest(BaseModel):
    title: str = Field(min_length=3)
    description: str = Field(min_length=3, max_length=100)
    priority: int = Field(gt=0, lt=6)
    completed: bool


# --- ROUTES ---


# 1. GET ALL
@app.get("/", status_code=status.HTTP_200_OK)
async def read_all(db: db_dependency):
    return db.query(Todos).all()


# 2. GET SINGLE BY ID
# db.query(Todos).filter
@app.get("/todo/{todo_id}", status_code=status.HTTP_200_OK)
async def read_todo(db: db_dependency, todo_id: int = Path(gt=0)):
    todo_model = db.query(Todos).filter(Todos.id == todo_id).first()
    if todo_model is not None:
        return todo_model
    raise HTTPException(status_code=404, detail="Todo not found.")


# 3. POST (Create)
@app.post("/todo", status_code=status.HTTP_201_CREATED)
async def create_todo(db: db_dependency, todo_request: TodoRequest):
    todo_model = Todos(**todo_request.model_dump())

    db.add(todo_model)
    db.commit()

