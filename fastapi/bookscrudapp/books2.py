from typing import Optional

from fastapi import FastAPI, Body, Path, Query, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()


class Book:
    id: int
    title: str
    author: str
    description: str
    rating: int

    def __init__(self, id, title, author, description, rating):
        self.id = id
        self.title = title
        self.author = author
        self.description = description
        self.rating = rating

# BaseModel??
class BookRequest(BaseModel):
    id : Optional[int] = None
    title: str = Field(min_length=5)
    author: str = Field(min_length=6)
    description: str = Field(min_length=10, max_length=120)
    rating: int = Field(default=0, gt=-1, lt=11)



BOOKS = [
    Book(1, 'Computer Science Pro', 'Author One', 'nice book', 8),
    Book(2, 'Computer Science Pro', 'Author Two', 'great book', 9),
    Book(3, 'HP1', 'Author Three', 'description', 7),
    Book(4, 'HP2', 'Author One', 'description', 8)
]


@app.get("/books")
async def get_all_books():
    return BOOKS


@app.post("/books/create-book")
async def create_book(new_book_request: BookRequest):
    new_book = Book(get_book_id(), **new_book_request.model_dump())
    BOOKS.append(new_book)

    return {"message": "Book added successfully", "book": new_book}


# validation for path param, > 0
# import Path from fastapi
@app.get("/book/{book_id}")
async def get_book_by_title(book_id: int = Path(..., gt=0)):
    for book in BOOKS:
        if book.id == book_id:
            return book
    raise HTTPException(status_code=404, detail="Book not found")


# validation for query param, > 0
@app.get("/books/")
async def get_books_by_rating(book_rating : int = Query(default=0, gt=0, lt = 11)):
    books_response = []
    for book in BOOKS:
        if book.rating == book_rating:
            books_response.append(book)

    # Check if we found anything after scanning all books
    if not books_response:
        raise HTTPException(status_code=404, detail="No books found with this rating")

    return books_response


# id needs to be mandatory for search
# best is to replace the old with new, old will be garbage collected
# how to send error if no id found
@app.put("/books/update-book")
async def update_book(book_request : BookRequest):
    if book_request.id is None:
        raise HTTPException(status_code=400, detail="Book ID is required for update")
    for i in range(len(BOOKS)):
        if BOOKS[i].id == book_request.id:
            BOOKS[i] = Book(**book_request.model_dump())
            return {"message": "Book updated successfully", "book": BOOKS[i]}

    raise HTTPException(status_code=404, detail="Book not found")


@app.delete("/books/{book_id}")
async def delete_book(book_id : int = Path(..., gt=0)):
    for book in BOOKS:
        if book.id == book_id:
            BOOKS.remove(book)
            return {"message": "Book deleted successfully", "book": BOOKS[0]}

    raise HTTPException(status_code=404, detail="Book not found")

def get_book_id():
    if not BOOKS:
        return 1
    # Find the highest existing ID in the list, then add 1
    return max(book.id for book in BOOKS) + 1
