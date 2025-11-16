class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.available = True

    def borrow(self):
        """Mark as borrowed if available."""
        if self.available:
            self.available = False
            return True
        return False

    def return_book(self):
        """Return the book (make available)."""
        self.available = True


class Library:
    def __init__(self):
        self.books = {}  # ISBN → Book object

    def add_book(self, isbn, book):
        self.books[isbn] = book

    def borrow_book(self, isbn):
        if isbn not in self.books:
            return "Book not found"

        book = self.books[isbn]
        if book.borrow():
            return f"You borrowed: {book.title}"

        return "Not available"

    def return_book(self, isbn):
        if isbn not in self.books:
            return "Book not found"

        self.books[isbn].return_book()
        return "Book returned"

    def list_available_books(self):
        """Return list of (isbn, title) for available books."""
        return [(isbn, b.title) for isbn, b in self.books.items() if b.available]


# -------------------- TESTING --------------------
if __name__ == "__main__":
    lib = Library()

    # Add books
    lib.add_book("ISBN123", Book("Harry Potter", "J.K. Rowling"))
    lib.add_book("ISBN456", Book("Atomic Habits", "James Clear"))
    lib.add_book("ISBN789", Book("Dune", "Frank Herbert"))

    print(lib.borrow_book("ISBN123"))       # Borrow success
    print(lib.borrow_book("ISBN123"))       # Already borrowed
    print(lib.list_available_books())       # Show only available
    print(lib.return_book("ISBN123"))       # Returned
    print(lib.list_available_books())       # All available again
