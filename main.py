from fastapi import FastAPI, HTTPException

app = FastAPI()

books = {
    "Things Fall Apart": {
        "title": "Things Fall Apart",
        "author": "Chinua Achebe",
        "publication_year": 1958,
    },
    "48 Laws of Power": {
        "title": "48 Laws of Power",
        "author": "Robert Greene",
        "publication_year": 1998,
    },
}


@app.get("/")
def read_root():
    return {"message": "Welcome to our Book Directory!"}


@app.get("/health")
def read_health():
    return {"status": "healthy"}


@app.get("/books")
def read_books():
    return list(books.values())


@app.get(
    "/books/{book_title}",
    responses={404: {"description": "Book not found"}},
)
def read_book(book_title: str):
    book = books.get(book_title)
    if book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    return book
