
# Books Project - In-Memory Library API

## Overview
This project implements a REST API for managing a library book inventory using in-memory storage with FastAPI/Flask/Spring Boot.

## Features
- **POST /books**: Add a new book with id, title, author, and year
- **GET /books/{id}**: Retrieve specific book details
- **GET /books/search?year=YYYY**: Filter books by publication year
- **DELETE /books/{id}**: Remove a book from inventory

## How I Thought
I designed this API with simplicity and scalability in mind:
- Used in-memory data structures for quick prototyping
- RESTful endpoints follow standard HTTP conventions
- Implemented search functionality to enable filtering capabilities
- Focused on CRUD operations as the core requirement

## Challenges Faced
- Managing concurrent requests with in-memory storage (no persistence)
- Validating book data before insertion
- Handling edge cases (duplicate IDs, invalid year formats)
- Ensuring proper HTTP status codes for different scenarios

## API Screenshots

### 1. Add Book (POST Request)
![POST /books endpoint](./photos/AddBook.PNG)

### 2. Get Book by ID (GET Request)
![GET /books/{id} endpoint](./photos/getBook.PNG)

### 3. Search Books by Year (GET Request)
![GET /books/search endpoint](./photos/searchbyYear.PNG)

### 4. Delete Book (DELETE Request)
![DELETE /books/{id} endpoint](./photos/removeBook.PNG)

