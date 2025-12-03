from typing import Optional
from sqlmodel import SQLModel, Field


class Book(SQLModel, table=True):
    id: int = Field(default=None, primary_key=True)
    title: str
    author: str
    year: Optional[int] | None = None
    isbn: Optional[str] | None = None
    available: bool = True
