### Error: `ModuleNotFoundError`

```text
File ".../todoapp/main.py", line 3, in <module>
    from database import engine
ModuleNotFoundError: No module named 'database'

```

* **Why it happens:** Standalone files like `books.py` live at the root and are easy for Python to grab. Folders like `todoapp` introduce a package hierarchy, so Python needs the full absolute path from the root.
* **The Rule:** Append all internal import statements with the package prefix (`from todoapp.models import ...` instead of `from models import ...`).

---

### Running the Folder-Based App

* **Run Command:**
```bash
PYTHONPATH=. uvicorn todoapp.main:app --reload

```


*(Run from the parent directory, unlike simple root-level files like `books.py`)*
* **Required Package Setup (`__init__.py` in all folders):**
```bash
touch todoapp/__init__.py todoapp/routers/__init__.py

```
stop the server and run
`uv pip install passlib bcrypt`