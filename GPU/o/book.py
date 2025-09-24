from pydantic import BaseModel, field_validator
from typing import List


class Book(BaseModel):
    title: str
    author: str
    pages: int

    @field_validator('pages')
    @classmethod
    def validate_pages(cls, value):
        if value > 10:
            return value
        raise ValueError('Sexy makshnaketz')


class BookList(BaseModel):
    books: List[Book]


book1 = BookList(books=[
    {'title': '', 'author': '', 'pages': 5}
])
print(book1.books[0])
