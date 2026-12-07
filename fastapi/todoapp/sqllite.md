
- brew install sqllite
- don't add todo.db, it will be generated auto after server restart
- navigate to the folder where `database.py` is defined
- `sqlite3 todos.db` in terminal
- `.schema` should show tables and indexes
  - if not check if `init_db()` has been called, until a route executes a query or saves a record, SQLAlchemy sometimes 
    holds off or the table check doesn't fully register until traffic hits the app.
  - can initialize manually too
    ```
      # Use FastAPI's lifespan to call it automatically when the server boots
      @asynccontextmanager
      async def lifespan(app: FastAPI):
        init_db()  # <--- Calls your method on startup
        yield
      ```
- `.quit`

- In the code you shared, look at the order: you're importing Base and engine from database right at the top, but the actual code that defines engine = create_engine(...) and Base = declarative_base() is sitting at the very bottom. 
- Because Python runs strictly top-to-bottom, when your code hits models.Base.metadata.create_all(bind=engine) halfway down, engine and Base haven't even been created yet. That's why SQLite returned no such table: todos.