- python web framework for building apis
- keep things simple but scalable
- create `FastAPI` env as `virtualenv`
  - go to fastapi folder and `python 3 -m venv fastapienv`
- activate `virtualenv` by installing dependencies
  - `source fastapienv/bin/activate`
  - will see `(fastapienv)` in terminal
  - to deactivate run `deactivate`
- pip runs inside `fastapienv`, so activate to run
- `pip install fastapi`
- `pip install "uvicorn[standard]"`
  - Installing `uvicorn[standard]` instead of plain uvicorn gives you C-based performance dependencies and essential production features like WebSocket support out of the box.

- ensure fastapi env is activated 
  - run `uvicorn books:app --reload`
    - reload every time code changes
  - `fastapi run books.py`
    - starts in production mode
  - `fastapi dev books.py`
    - dev mode
  - for new app in books2
    - `fastapi run books2.py`

#### SWAGGER
FastAPI automatically generates interactive Swagger UI documentation. Once your application is running, you can access it in your web browser at:
`http://127.0.0.1:8000/docs`


#### STARLETTE
FastAPI is built directly on top of Starlette for its web routing and ASGI handling. In fact, when you do 
from fastapi import status, FastAPI is just re-exporting those exact status codes from Starlette under the hood.

- import FastAPI Body

#### TODO : 
In Python, the choice between dot notation `(object.property)` and bracket notation `(object["key"])` comes down to what kind of data structure you are working with and when the property name is known.

#### Pydantic
- python library used for data validation
- comes bundled wit fastapi
- ** will pass the key/value from dto into resource/data model constructor, expands all entries

when sending the req dto dont send id, generate separately and then `model_dump`
