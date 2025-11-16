# class Library:
#   def __init__(self):
#     self.books = {"Harry Potter": True, "Narnia": True}
    
#   def borrow(self, title):
#     try:
#       if title not in self.books:
#         raise KeyError("Book not found!")
#       if not self.books[title]:
#         return "Book already borrowed"
#       self.books[title] = False
#       return "Borrowed Successfully!"
#     except KeyError as e:
#       return str(e)
    
# books = books.borrow()

class Animal:
    def make_sound(self):
        pass

class Dog(Animal):
    def make_sound(self):
        return "Woof"

class Cat(Animal):
    def make_sound(self):
        return "Meow"

def play_sound(animal: Animal):
    print(animal.make_sound())
class Cow(Animal):
    def make_sound(self):
        return "Moo"

c = Cat()
d=Dog()

e= Cow()

play_sound(e)

play_sound(d)