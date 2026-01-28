# # from fastapi import FastAPI
# # from fastapi.middleware.cors import CORSMiddleware

# # from routers import add_services, crud

# # app = FastAPI(title="Book Library API")

# # # 🌐 CORS
# # app.add_middleware(
# #     CORSMiddleware,
# #     allow_origins=["*"],
# #     allow_credentials=True,
# #     allow_methods=["*"],
# #     allow_headers=["*"],
# # )

# # # 📌 Routers
# # app.include_router(add_services.router)
# # app.include_router(crud.router)

# # @app.get("/")
# # def home():
# #     return {"message": "Book Library API running 🚀"}


# # ----------------------------
# # Step 1: Imports
# # ----------------------------
# from fastapi import FastAPI, HTTPException
# from pydantic import BaseModel
# from typing import List

# # ----------------------------
# # Step 2: App Initialize
# # ----------------------------
# app = FastAPI(
#     title="In-Memory Library API",
#     description="Library Management using FastAPI with RAM storage",
#     version="1.0"
# )

# # ----------------------------
# # Step 3: In-Memory Storage (RAM)
# # ❌ No Database
# # ✅ Data lives only till server is running
# # ----------------------------
# books_db = []

# # ----------------------------
# # Step 4: Book Model (Schema)
# # ----------------------------
# class Book(BaseModel):
#     id: int
#     title: str
#     author: str
#     year: int

# # ----------------------------
# # Step 5: POST /books
# # Add a book to RAM
# # ----------------------------
# @app.post("/books")
# def add_book(book: Book):
#     # Check duplicate ID
#     for b in books_db:
#         if b["id"] == book.id:
#             raise HTTPException(
#                 status_code=400,
#                 detail="Book with this ID already exists"
#             )

#     books_db.append(book.dict())
#     return {
#         "message": "Book added successfully",
#         "book": book
#     }

# # ----------------------------
# # Step 6: GET /books/{id}
# # Get book by ID
# # ----------------------------
# @app.get("/books/{id}")
# def get_book(id: int):
#     for book in books_db:
#         if book["id"] == id:
#             return book

#     raise HTTPException(
#         status_code=404,
#         detail="Book not found"
#     )

# # ----------------------------
# # Step 7: GET /books/search?year=2024
# # Filter books by year
# # ----------------------------
# @app.get("/books/search", response_model=List[Book])
# def search_books(year: int):
#     result = []

#     for book in books_db:
#         if book["year"] == year:
#             result.append(book)

#     return result

# # ----------------------------
# # Step 8: DELETE /books/{id}
# # Delete book from RAM
# # ----------------------------
# @app.delete("/books/{id}")
# def delete_book(id: int):
#     for book in books_db:
#         if book["id"] == id:
#             books_db.remove(book)
#             return {"message": "Book deleted successfully"}

#     raise HTTPException(
#         status_code=404,
#         detail="Book not found"
#     )

# # ----------------------------
# # Step 9: Root Test Endpoint
# # ----------------------------
# @app.get("/")
# def home():
#     return {"status": "Library API running (In-Memory)"}

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

# ---------------------------------
# App Initialization
# ---------------------------------
app = FastAPI(
    title="In-Memory Library API",
    description="FastAPI Library Management using RAM storage only",
    version="1.0"
)

# ---------------------------------
# In-Memory Storage (RAM)
# ---------------------------------
books_db = []

# ---------------------------------
# Book Schema
# ---------------------------------
class Book(BaseModel):
    id: int
    title: str
    author: str
    year: int

# ---------------------------------
# Root Endpoint
# ---------------------------------
@app.get("/")
def home():
    return {"message": "In-Memory Library API is running"}

# ---------------------------------
# SEARCH ROUTE (IMPORTANT: ABOVE ID ROUTE)
# ---------------------------------
@app.get("/books/search", response_model=List[Book])
def search_books(year: int):
    result = []
    for book in books_db:
        if book["year"] == year:
            result.append(book)
    return result

# ---------------------------------
# ADD BOOK
# ---------------------------------
@app.post("/books")
def add_book(book: Book):
    for b in books_db:
        if b["id"] == book.id:
            raise HTTPException(
                status_code=400,
                detail="Book with this ID already exists"
            )

    books_db.append(book.dict())
    return {
        "message": "Book added successfully",
        "book": book
    }

# ---------------------------------
# GET BOOK BY ID
# ---------------------------------
@app.get("/books/{id}")
def get_book(id: int):
    for book in books_db:
        if book["id"] == id:
            return book

    raise HTTPException(
        status_code=404,
        detail="Book not found"
    )

# ---------------------------------
# DELETE BOOK
# ---------------------------------
@app.delete("/books/{id}")
def delete_book(id: int):
    for book in books_db:
        if book["id"] == id:
            books_db.remove(book)
            return {"message": "Book deleted successfully"}

    raise HTTPException(
        status_code=404,
        detail="Book not found"
    )