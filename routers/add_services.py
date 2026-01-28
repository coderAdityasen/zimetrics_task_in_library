# from fastapi import APIRouter, Depends
# from sqlalchemy.orm import Session

# from database import get_db
# from schemas import BookCreate
# from models import Book

# router = APIRouter(
#     prefix="/books",
#     tags=["Books"]
# )

# @router.post("/")
# def add_book(book: BookCreate, db: Session = Depends(get_db)):
#     new_book = Book(**book.dict())
#     db.add(new_book)
#     db.commit()
#     db.refresh(new_book)
#     return {
#         "message": "Book added successfully",
#         "book": new_book
#     }
