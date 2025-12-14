def book_details(book_id, title, author, price):
    result = (
        f"Book ID: {book_id}\n"
        f"Title: {title}\n"
        f"Author: {author}\n"
        f"Price: {price}"
    )
    return result


if __name__ == "__main__":
    book_id = "B201"
    title = "Python Basics"
    author = "Guido"
    price = 399

    print(book_details(book_id, title, author, price))
