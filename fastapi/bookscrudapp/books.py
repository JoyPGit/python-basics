from fastapi import FastAPI, Body, HTTPException, status
from starlette.status import HTTP_404_NOT_FOUND

app = FastAPI()

BOOKS = [
    {"title": "Title one", "author": "Author One", "category": "science"},
    {"title": "Title Two", "author": "Author Two", "category": "science"},
    {"title": "Title Three", "author": "Author Three", "category": "history"},
    {"title": "Title Four", "author": "Author Four", "category": "math"},
    {"title": "Title Five", "author": "Author Five", "category": "history"},
    {"title": "Title Six", "author": "Author One", "category": "history"},
    {"title": "Title one", "author": "Author Two", "category": "math"},
]


@app.get("/")
async def get_root():
    return {"message": "Hello Joy"}


@app.get("/books")
async def get_all_books():
    return BOOKS


@app.get("/book/{book_title}")
async def get_book_by_title(book_title: str):
    for book in BOOKS:
        if book["title"].lower() == book_title.lower():
            return book
    raise HTTPException(status_code=HTTP_404_NOT_FOUND, detail="Book not found")


@app.get("/books/")
async def get_books_by_category(category: str):
    books_response = [book for book in BOOKS if book["category"].lower() == category.lower()]
    if not books_response:
        raise HTTPException(status_code=HTTP_404_NOT_FOUND, detail="No books found for this category")
    return books_response


@app.get("/books/{book_author}/")
async def get_books_by_author_and_category(book_author: str, category: str):
    books_response = [
        book for book in BOOKS
        if book["author"].lower() == book_author.lower() and book["category"].lower() == category.lower()
    ]
    if not books_response:
        raise HTTPException(status_code=HTTP_404_NOT_FOUND, detail="No books found")
    # alternate way
    # if len(books_response) == 0:
    #     raise HTTPException(HTTP_404_NOT_FOUND)
    return books_response


@app.post("/books/create-book")
async def create_book(new_book: dict = Body(...)):
    BOOKS.append(new_book)
    return {"message": "Book added successfully", "book": new_book}

# updated book = Body()
# Using dict in updated_book: dict = Body() tells FastAPI to accept any raw JSON
# dictionary sent in the request body without enforcing a strict data shape.
@app.put("/books/update-book")
async def update_book(updated_book: dict = Body()):
    for i in range(len(BOOKS)):
        # Fixed: Use dictionary key lookup ["title"] instead of dot notation .title
        if BOOKS[i].get("title").lower() == updated_book.get("title", "").lower():
            BOOKS[i] = updated_book
            return {"message": "Book updated successfully", "book": updated_book}

    raise HTTPException(status_code=HTTP_404_NOT_FOUND, detail="Book to update not found")


@app.delete("/books/delete-book/{book_title}")
# remove vs pop
async def delete_book(book_title: str):
    for book in BOOKS:
        if book.get("title", "").lower() == book.get("title", "").lower():
            BOOKS.remove(book)
