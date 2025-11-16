class Book:
    total_books = 0

    def __init__(self, title, author, pages, genre):
        # instance attribute
        self.title = title
        self.author = author
        self.pages = pages
        self._genre = genre  # protected attribute
book1 = Book("1984", "George Orwell", 328, "Dystopian")
book2 = Book("The Hobbit", "J.R.R. Tolkien", 310, "Fantasy")

print(f"Title: {book1.title}, Author: {book1.author}, Pages: {book1.pages}, Genre: {book1._genre}")
print(f"Title: {book2.title}, Author: {book2.author}, Pages: {book2.pages}, Genre: {book2._genre}")