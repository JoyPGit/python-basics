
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

---

- how `init_db` defined below gets called in `lifespan`
  - Python reads your entire script from top to bottom when it first starts up. By the time Uvicorn actually boots your app and triggers the lifespan function, Python has already finished reading the entire file and has stored init_db() in memory.

- why different for variables?
- 1. Inside a Function (def) — Lazy Lookup
When Python reads async def lifespan(app: FastAPI):, it does not run the code inside it yet. It simply compiles the function body and makes a note: "When lifespan is eventually called, look up init_db in the global module scope."

Because lifespan is only called later by Uvicorn after the entire file has finished loading, Python has already reached the bottom of the file and defined init_db (or any other global variable defined lower down).

2. Outside a Function (Top-Level) — Immediate Execution
Any variable or statement sitting at the top level (unindented) runs immediately on the exact line Python reads it. If you try to use a variable at the top level before Python has reached the line where it is created, Python crashes with a NameError because that variable does not exist in memory yet.

- so, in short, for functions it works wherever you define it