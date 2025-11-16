class Book:
 total_books = 0
 def __init__(self, title, author):
 # instance attribute
  self.title = title
  self.author = author
  self.__class__.total_books += 1
