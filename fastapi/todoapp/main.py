from contextlib import asynccontextmanager

from todoapp.database import engine
from fastapi import FastAPI
import todoapp.models
from todoapp.routers import auth
from todoapp.routers import todos


# --- DATABASE INIT ---
# models.Base (which holds the blueprints of all your tables) and
# engine (which points directly to your database file, like todos.db).
# bind=engine is the crucial link. When you call SessionLocal() inside your get_db() function,
# SQLAlchemy says: "Create a new session, and bind it to this specific engine
# so it knows where to read and write data."
def init_db():
  todoapp.models.Base.metadata.create_all(bind=engine)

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


# --- CORE APP ---
app = FastAPI(lifespan=lifespan)

# --- INCLUDE ROUTERS ---
app.include_router(auth.auth_router)
app.include_router(todos.todo_router)
