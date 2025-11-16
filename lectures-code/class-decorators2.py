class Book:
    """
    A class representing a book with a title, author, and price.
    """
    def __init__(self, title, author, price):
        """
        Initializes a new Book instance.

        :param title: The title of the book (string).
        :param author: The author of the book (string).
        :param price: The price of the book (float or int).
        """
        self.title = title
        self.author = author
        self.price = price

    def __str__(self):
        """
        Returns a string representation of the Book object 
        in the format "Title: [title], Author: [author], Price: $[price]".
        """
        return f"Title: {self.title}, Author: {self.author}, Price: ${self.price:.2f}"

# --- Example Usage ---
# Create an instance of the Book class
my_book = Book("The Hitchhiker's Guide to the Galaxy", "Douglas Adams", 12.50)

# Print the object, which automatically calls the __str__ method
print(my_book)

# Another example with a different price format
another_book = Book("Pride and Prejudice", "Jane Austen", 9.99)
print(another_book)