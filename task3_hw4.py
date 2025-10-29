from pydantic import field_validator

class Book(BaseModel):
    title: str
    author: str
    year: int
    available: bool
    categories: list[str]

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
    def validate_categories(cls, v: list[str]) -> list[str]:
        if not v:
            raise ValueError('Книга должна иметь хотя бы одну категорию')
        return [cat.strip().lower() for cat in v if cat.strip()]
    
class Library(BaseModel):
    books: list[Book]
    users: list[User]

    def total_books(self) -> int:
        return len(self.books)
    