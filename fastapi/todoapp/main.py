from contextlib import asynccontextmanager

from fastapi import FastAPI, Depends
import models
from database import SessionLocal, engine # engine is the var declared in database file
from models import Todos
from sqlalchemy.orm import Session
from typing import Annotated

from websockets.utils import apply_mask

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
  print("Server session closed")  # check why not printed in console

app = FastAPI()

def init_db():
  models.Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
        print("Database session closed for this request")  # prints when a request finishes
    finally:
        db.close()

# Annotated imported from typing

@app.get("/")
async def read_all(db: Annotated[Session, Depends(get_db)]):
    return db.query(Todos).all()
