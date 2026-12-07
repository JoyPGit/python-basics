from contextlib import asynccontextmanager
from typing import Annotated

from database import SessionLocal, engine
from fastapi import Depends, FastAPI, HTTPException, Path, status
import models
from models import Todos
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session


# --- LIFESPAN ---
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


# get_db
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
# same model_dump
# why empty object w/o `db.refresh(todo_model)`
# SQLAlchemy doesn't automatically update your local Python object with an extra query
# for two main reasons:
# 1. Performance: If you are inserting thousands of rows in a batch, running an extra SELECT query after every single
# insert just to fetch the new id would cause massive performance slowdowns. SQLAlchemy avoids unnecessary database roundtrips by default.
#
# 2. State Separation: SQLAlchemy keeps track of object states. Once a transaction is committed, the session considers
# the object detached or expired until you explicitly ask it to sync back up.
@app.post("/todo", status_code=status.HTTP_201_CREATED)
async def create_todo(db: db_dependency, todo_request: TodoRequest):
    todo_model = Todos(**todo_request.model_dump())

    db.add(todo_model)
    db.commit()
    db.refresh(todo_model)
    return todo_model


# 4. PUT (Update)
# db: db_dependency: Injects an active SQLAlchemy database session using your custom get_db() generator wrapped in Annotated.
# todo_request: TodoRequest: Automatically expects a JSON body in the incoming HTTP request and validates it against your Pydantic schema (TodoRequest).
@app.put("/todo/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
async def update_todo(
        db: db_dependency, todo_request: TodoRequest, todo_id: int = Path(gt=0)
):
    todo_model = db.query(Todos).filter(Todos.id == todo_id).first()
    if todo_model is None:
        raise HTTPException(status_code=404, detail="Todo not found.")

    todo_model.update_from_request(todo_request)

    db.add(todo_model)
    db.commit()


# 5. DELETE
# query().filter().first()
@app.delete("/todo/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_todo(db: db_dependency, todo_id: int = Path(gt=0)):
    todo_model = db.query(Todos).filter(Todos.id == todo_id).first()
    if todo_model is None:
        raise HTTPException(status_code=404, detail="Todo not found.")

    db.query(Todos).filter(Todos.id == todo_id).delete()
    db.commit()
    
