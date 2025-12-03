from models.book import Book
from sqlmodel import select


def create_book(payload: Book, db):
    db.add(payload)
    db.commit()
    return payload


def get_book_by_id(book_id: int, db):
    statment = select(Book).where(Book.id == book_id)
    book = db.exec(statment).first()
    return book


def get_all_books(db):
    statment = select(Book)
    books = db.exec(statment).all()
    return books


def delete_book_by_id(book_id: int, db):
    statment = select(Book).where(Book.id == book_id)
    book = db.exec(statment).first()
    if book:
        db.delete(book)
        db.commit()
        return {"message": "Book deleted successfully"}
    return {"message": "Book not found"}


def update_book_by_id(book_id: int, updated_book: Book, db):
    statement = select(Book).where(Book.id == book_id)
    book = db.exec(statement).first()
    if book:
        book.title = updated_book.title
        book.author = updated_book.author
        book.available = updated_book.available
        book.year = updated_book.year
        book.isbn = updated_book.isbn
        db.add(book)
        db.commit()
        db.refresh(book)
        return book
