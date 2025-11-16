# Media Class Hierachy
class Media:
  def __init__(self, title, author, year):
    self.title = title
    self.author = author
    self.year = year
  def display_info(self):
    print(f"Title: {self.title}")
    print(f"Author: {self.author}")
    print(f"Year: {self.year}")
    
  def __str__(self):
    return f"{self.title} ({self.year} - {self.author})"


class Book(Media):
  def __init__(self, title, author, year, num_pages):
    super().__init__(title, author, year)
    self.author = author
    self.num_pages = num_pages    
  def display_info(self):
    super().display_info()
    print(f"Author: {self.author}")
    print(f"Number of Pages: {self.num_pages}")
  def __str__(self):
    return f"Book: '{self.title}' by {self.author} ({self.year})"

class DVD(Media):
  def __init__(self, title, author, year, duration, genre):
    self.genre = genre
    super().__init__(title, author, year)
    self.duration = duration
  def display_info(self):
    super().display_info()
    print(f"Duration: {self.duration} minutes")
    print(f"Genre: {self.genre}")

class Magazine(Media):
  def __init__(self, title, author, year, issue_number):
    super().__init__(title, author, year)
    self.issue_number = issue_number
  def display_info(self):
    super().display_info()
    print(f"Issue Number: {self.issue_number}")

# Example usage:
if __name__ == "__main__":
  book = Book("1984", "George Orwell", 1949, 328)
  dvd = DVD("Inception", "Christopher Nolan", 2010, 148, "Science Fiction")
  magazine = Magazine("National Geographic", "Various", 2021, 5)
  media_items = [book, dvd, magazine]
  for item in media_items:
    print("\n---Media Info ---")
    item.display_info()
  print("\nString Representations:")
  print (str(book))
