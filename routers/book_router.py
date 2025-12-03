from fastapi import APIRouter
from models.book import Book
from typing import Annotated
from fastapi import Depends
from sqlmodel import Session
from service import book_service
from models.db import get_db

book = APIRouter()


@book.post("/v1/books",
           summary="Create a new book",
           description="Create a new book with the given details.",
           tags=["Books"]
           )
async def createBook(book: Book, db: Annotated[Session, Depends(get_db)]):
    return book_service.create_book(book, db)


@book.get("/v1/books/{book_id}",
          summary="Get details of a specific book",
          description="Retrieve detailed information for a book using their unique ID.",
          tags=["Books"])
async def getBookById(book_id: int, db: Annotated[Session, Depends(get_db)]):
    return book_service.get_book_by_id(book_id, db)


@book.get("/v1/books",
          summary="Get a list of all books",
          description="Retrieve a list of all books in the system.",
          tags=["Books"])
async def getAllBooks(db: Annotated[Session, Depends(get_db)]):
    return book_service.get_all_books(db)


@book.delete("/v1/books/{book_id}",
             summary="Delete a specific book",
             description="Delete a book from the system using their unique ID.",
             tags=["Books"])
async def deleteBookById(book_id: int, db: Annotated[Session, Depends(get_db)]):
    return book_service.delete_book_by_id(book_id, db)


@book.put("/v1/books/{book_id}",
          summary="Update a specific book",
          description="Update the details of a book using their unique ID.",
          tags=["Books"])
async def updateBookById(book_id: int, updated_book: Book, db: Annotated[Session, Depends(get_db)]):
    return book_service.update_book_by_id(book_id, updated_book, db)
