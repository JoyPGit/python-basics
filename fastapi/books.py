from http.client import HTTPException
from unicodedata import category

import fastapi
from fastapi import FastAPI
from starlette.status import HTTP_207_MULTI_STATUS, HTTP_404_NOT_FOUND

# fast api application
# books:app -> the app is used in command `uvicorn books:app --reload`
app = FastAPI()

BOOKS = [
    {"title": "Title one", "author": "Author One", "category": "science"},
    {"title": "Title Two", "author": "Author Two", "category": "science"},
    {"title": "Title Three", "author": "Author Three", "category": "history"},
    {"title": "Title Four", "author": "Author Four", "category": "math"},
    {"title": "Title Five", "author": "Author Five", "category": "history"},
    {"title": "Title Six", "author": "Author One", "category": "science"},
    {"title": "Title one", "author": "Author Two", "category": "math"},
]


@app.get("/")
async def get_api():
    return {"message": "Hello Joy"}


@app.get("/books")
async def get_api():
    return BOOKS

# path param book_title is of type string, needs to be specified
@app.get("/book/{book_title}")
async def get_api(book_title: str):
    for book in BOOKS:
        if book["title"].lower() == book_title.lower():
            return book
    else:
        raise HTTPException(HTTP_404_NOT_FOUND)

# query param
@app.get("/books/")
async def get_api(category: str):
    books_response = []
    for book in BOOKS:
        if book["category"].lower() == category.lower():
            books_response.append(book)
    if not books_response:
        raise HTTPException(HTTP_404_NOT_FOUND)
    # alternate way
    # if len(books_response) == 0:
    #     raise HTTPException(HTTP_404_NOT_FOUND)
    return books_response
