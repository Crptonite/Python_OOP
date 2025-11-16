class Book:
    def __init__(self, title, author, isbn):
        self.title = title       # public attribute
        self.author = author     # public attribute
        self.__isbn = isbn       # private attribute

    # Method to return book information
    def get_book_info(self):
        return f"Book Title: {self.title}, Author: {self.author}"

    # Read-only property for ISBN
    @property
    def isbn(self):
        return self.__isbn


# --- Main Program ---
# Get user input
title = input("Enter book title: ")
author = input("Enter author: ")
isbn = input("Enter ISBN: ")

# Create a Book object
book = Book(title, author, isbn)

# Display results
print(book.get_book_info())
print(f"ISBN: {book.isbn}")
