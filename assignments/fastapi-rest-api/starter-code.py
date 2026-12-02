from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Book API")


class Book(BaseModel):
    id: int
    title: str
    author: str


class BookCreate(BaseModel):
    title: str
    author: str


books = [
    Book(id=1, title="The Hobbit", author="J.R.R. Tolkien"),
]


@app.get("/")
def read_root():
    # TODO: Return a welcome message for the Book API.
    pass


@app.get("/books", response_model=list[Book])
def list_books():
    # TODO: Return the current collection of books.
    pass


@app.get("/books/{book_id}", response_model=Book)
def get_book(book_id: int):
    # TODO: Find and return the book, or raise HTTPException with status code 404.
    pass


@app.post("/books", response_model=Book, status_code=201)
def create_book(book: BookCreate):
    # TODO: Create a Book with a unique ID, add it to the collection, and return it.
    pass
