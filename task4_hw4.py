class BookNotAvailable(Exception):
    """ 
    используется в задании 2     
    def is_book_borrow(title: str) -> bool:
        book = find_book(title)
        if book is None:
            raise ValueError(f"Книга '{title}' не найдена")
        if not book.available:
            raise BookNotAvailable(f"Книга '{}' недоступна для выдачи")
        return True"""
    pass

import functools
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.gelLogger("library")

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