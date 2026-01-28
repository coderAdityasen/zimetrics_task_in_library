# from fastapi import APIRouter, Depends, HTTPException
# from sqlalchemy.orm import Session

# from database import get_db
# from models import Book

# router = APIRouter(
#     prefix="/books",
#     tags=["Books"]
# )

# # 📚 Get all books
# @router.get("/")
# def get_all_books(db: Session = Depends(get_db)):
#     return db.query(Book).all()

# # 📖 Get single book by ID
# @router.get("/{book_id}")
# def get_book(book_id: int, db: Session = Depends(get_db)):
#     book = db.query(Book).filter(Book.id == book_id).first()
#     if not book:
#         raise HTTPException(status_code=404, detail="Book not found")
#     return book

# # ❌ Delete book
# @router.delete("/{book_id}")
# def delete_book(book_id: int, db: Session = Depends(get_db)):
#     book = db.query(Book).filter(Book.id == book_id).first()
#     if not book:
#         raise HTTPException(status_code=404, detail="Book not found")

#     db.delete(book)
#     db.commit()
#     return {"message": "Book deleted successfully"}
