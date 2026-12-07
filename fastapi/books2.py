from fastapi import FastAPI, Body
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


class BookRequest(BaseModel):
    title: str = Field(min_length=5)
    author: str = Field(min_length=6)
    description: str = Field(min_length=10, max_length=120)
    rating: int = Field(default=0, gt=-1, lt=11)


# BaseModel??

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


def get_book_id():
    if not BOOKS:
        return 1
    # Find the highest existing ID in the list, then add 1
    return max(book.id for book in BOOKS) + 1
