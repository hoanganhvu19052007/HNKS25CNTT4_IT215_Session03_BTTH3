from fastapi import FastAPI

books = [
    {
        "id": 1,
        "title": "Python Basic",
        "author": "Nguyen Van A",
        "category": "programming",
        "year": 2020,
        "is_available": True,
    },
    {
        "id": 2,
        "title": "Web Development",
        "author": "Tran Thi B",
        "category": "web",
        "year": 2021,
        "is_available": False,
    },
    {
        "id": 3,
        "title": "Database Design",
        "author": "Le Van C",
        "category": "database",
        "year": 2019,
        "is_available": True,
    },
    {
        "id": 4,
        "title": "Network Basics",
        "author": "Pham Thi D",
        "category": "network",
        "year": 2018,
        "is_available": True,
    },
    {
        "id": 5,
        "title": "Advanced Python",
        "author": "Nguyen Van A",
        "category": "programming",
        "year": 2024,
        "is_available": False,
    },
    {
        "id": 6,
        "title": "FastAPI Basic",
        "author": "Nguyen Van A",
        "category": "web",
        "year": 2023,
        "is_available": True,
    },
]

app = FastAPI()


@app.get("/books/statistics")
def get_book_statistics():
    total_books = len(books)
    available_books = 0
    borrowed_books = 0
    for b in books:
        if b["is_available"]:
            available_books += 1
        else:
            borrowed_books += 1

    return {
        "total_books": total_books,
        "available_books": available_books,
        "borrowed_books": borrowed_books,
    }


@app.get("/books/categories")
def get_books_categories():
    categories_set = set()
    for b in books:
        categories_set.add(b["category"])

    categories_list = list(categories_set)
    return {"categories": categories_list}


@app.get("/books/latest")
def get_boooks_latest():
    if len(books) == 0:
        return {"message": "No books available"}

    latest = books[0]
    for b in books:
        if b["year"] > latest["year"]:
            latest = b

    return latest
