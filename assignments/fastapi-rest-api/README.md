# 📘 Assignment: Building REST APIs with FastAPI

## 🎯 Objective

Build a small REST API for managing books with FastAPI. Practice defining routes, validating request data with Pydantic models, and returning appropriate responses.

## 📝 Tasks

### 🛠️ Create API Routes

#### Description
Complete the FastAPI application with routes that let clients view the book collection and retrieve an individual book.

#### Requirements
Completed program should:

- Create a FastAPI application
- Implement `GET /` with a short welcome message
- Implement `GET /books` to return the collection of books
- Implement `GET /books/{book_id}` to return one book by its ID
- Return an HTTP 404 response when the requested book does not exist


### 🛠️ Accept and Validate New Books

#### Description
Use a Pydantic model to define the data required to add a book, then create a route that accepts and stores a new book.

#### Requirements
Completed program should:

- Define a request model with required `title` and `author` string fields
- Implement `POST /books` to accept a book in the request body
- Assign each new book a unique ID and add it to the collection
- Return the created book with HTTP status code `201`
- Let FastAPI reject requests that omit required fields or provide values of the wrong type


### 🛠️ Run and Explore the API

#### Description
Run the application locally and use FastAPI's generated documentation to try each route.

#### Requirements
Completed program should:

- Start the application with Uvicorn
- Open `/docs` and use the interactive API documentation to call each route
- Verify that creating a book changes the collection returned by `GET /books`
- Verify that an unknown book ID returns HTTP 404
