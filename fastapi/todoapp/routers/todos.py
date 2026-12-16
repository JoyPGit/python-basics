from typing import Annotated

from todoapp.database import SessionLocal
from fastapi import Depends, HTTPException, Path, status, APIRouter
from todoapp.models.model import Todos
from todoapp.schemas import schema
from sqlalchemy.orm import Session


# engine (in database.py) creates the connection, while init_db() builds the tables,
# and get_db() hands out a temporary workspace (session) for each user request.
def get_db():
    db = SessionLocal()
    try:
        yield db
        print("Database session closed for this request")  # prints when a request finishes
    finally:
        db.close()


# get_db
db_dependency = Annotated[Session, Depends(get_db)]

todo_router = APIRouter()

# --- ROUTES ---

# 1. GET ALL
@todo_router.get("/todo/all", status_code=status.HTTP_200_OK)
async def read_all(db: db_dependency):
    return db.query(Todos).all()


# 2. GET SINGLE BY ID
# db.query(Todos).filter
@todo_router.get("/todo/{todo_id}", status_code=status.HTTP_200_OK)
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
@todo_router.post("/todo", status_code=status.HTTP_201_CREATED)
async def create_todo(db: db_dependency, todo_request: schema.TodoRequest):
    todo_model = Todos(**todo_request.model_dump())

    db.add(todo_model)
    db.commit()
    db.refresh(todo_model)
    return todo_model


# 4. PUT (Update)
# db: db_dependency: Injects an active SQLAlchemy database session using your custom get_db() generator wrapped in Annotated.
# todo_request: TodoRequest: Automatically expects a JSON body in the incoming HTTP request and validates it against your Pydantic schema (TodoRequest).
@todo_router.put("/todo/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
async def update_todo(
        db: db_dependency, todo_request: schema.TodoRequest, todo_id: int = Path(gt=0)
):
    todo_model = db.query(Todos).filter(Todos.id == todo_id).first()
    if todo_model is None:
        raise HTTPException(status_code=404, detail="Todo not found.")

    todo_model.update_from_request(todo_request)

    db.add(todo_model)
    db.commit()


# 5. DELETE
# query().filter().first()
@todo_router.delete("/todo/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_todo(db: db_dependency, todo_id: int = Path(gt=0)):
    todo_model = db.query(Todos).filter(Todos.id == todo_id).first()
    if todo_model is None:
        raise HTTPException(status_code=404, detail="Todo not found.")

    db.query(Todos).filter(Todos.id == todo_id).delete()
    db.commit()

