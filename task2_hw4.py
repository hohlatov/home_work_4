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

    