from pydantic import BaseModel, EmailStr
from typing import List
from pydantic import field_validator

class Book(BaseModel):
    title: str
    author: str
    year: int
    available: bool
    categories: List[str]

    @field_validator('year')
    @classmethod
    def validate_year(cls, v: int) -> int:
        from datetime import datetime
        current_year = datetime.now().year
        if v < 0 or v > current_year:
            raise ValueError('Год должен быть в разумных пределах')
        return v
    
    @field_validator('categories')
    @classmethod
    def validate_categories(cls, v: List[str]) -> List[str]:
        if not v:
            raise ValueError('Книга должна иметь хотя бы одну категорию')
        return [cat.strip().lower() for cat in v if cat.strip()]
    
    
class User(BaseModel):
    name: str
    email: EmailStr
    membership_id: str

class Library(BaseModel):
    books: List[Book]
    users: List[User]

    def total_books(self) -> int:
        return len(self.books)

from typing import Optional, List

books_db: List[Book] = []
users_db: List[User] = []

def add_book(book: Book) -> Book:
    books_db.append(book)
    return book

def find_book(title: str) -> Optional[Book]:
    for book in books_db:
        if book.title == title:
            return book
    return None

def is_book_borrow(title: str) -> bool:
    book = find_book(title)
    if book is None:
        raise ValueError(f"Книга '{title}' не найдена")
    if not book.available:
        raise BookNotAvailable(f"Книга '{title}' недоступна для выдачи")
    return True

def return_book(title: str) -> Book:
    book = find_book(title)
    if book is None:
        raise ValueError(f"Книга '{title}' не найдена")
    book.available = True
    return book



    
class BookNotAvailable(Exception):
    pass

import functools
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("library")

def log_operation(func):
    @functools.wraps(func)
    def wrapper (*args, **kwargs):
        try:
            result = func(*args, **kwargs)
            logger.info(f"Успешно выполнена операция: {func.__name__} с аргументами {args}, {kwargs}")
            return result
        except Exception as e:
            logger.error(f"Ошибка в операции {func.__name__}: {e}")
            raise
        return wrapper
    
@log_operation
def add_book(book: Book) -> Book:
    books_db.append(book)
    return book

@log_operation
def is_book_borrow(title: str) -> bool:
    book = find_book(title)
    if book is None:
        raise ValueError(f"Книга '{title}' не найдена")
    if not book.available:
        raise BookNotAvailable(f"Книга '{title}' недоступна для выдачи")
    return True

@log_operation
def return_book(title: str) -> Book:
    book = find_book(title)
    if book is None:
        raise ValueError("Книга '{title}' не найдена")
    book.available = True
    return book

if __name__ == "__main__":
    book1 = Book(
        title="1984",
        author="Джордж Оруэлл",
        year=1949,
        available=True,
        categories=["антиутопия","роман"]
    )
    book2 = Book(
        title="Гарри Поттер",
        author="Дж. К. Роулинг",
        year=1997,
        available=False,
        categories=["фэнтези"]
    )

    add_book(book1)
    add_book(book2)

    lib = Library(books=books_db, users=[])

    print("Книге всего:", lib.total_books())
    print("Доступна ли '1984'?", is_book_borrow("1984"))

    try:
        is_book_borrow("Гарри Поттер")
    except BookNotAvailable as e:
        print("Ошибка:", e)

    return_book("Гарри Поттер")
    print("Теперь книга 'Гарри Поттер' доступна:", find_book("Гарри Поттер").available)