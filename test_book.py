from book import book_details

def test_book_details():
    expected_output = (
        "Book ID: B201\n"
        "Title: Python Basics\n"
        "Author: Guido\n"
        "Price: 399"
    )

    assert book_details("B201", "Python Basics", "Guido", 399) == expected_output
