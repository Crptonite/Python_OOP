class Library:
  def __init__(self, name):
    self.name = name
    self.collection = set()
  def add_book(self, title):
    """
    Adds a book title to the library collection
    """
    self.collection.add(title)
    print(f"Added: '{title} to the library")
  def __contains__(self, title):
    return title in self.collection

# Example Usage
# Create a library instance
main_library = Library("City Central")
main_library.add_book("Mr Wally")
main_library.add_book("The Great Gatsby")
main_library.add_book("1993")
print("\n--- Checking for Books ('in operator') ---")
search_title_1 = "The Great Gatsby"
is_present_1 = search_title_1 in main_library
print(f"Is '{search_title_1}' in {main_library.name}? -> {is_present_1}") 

#2. Check for a book that is NOT in the collection
search_title_2 = "To Kill a Mockingbird"
is_present_2 = search_title_2 in main_library
print(f"Is '{search_title_2}' in {main_library.name}? -> {is_present_2}")

#3 Check for a title with different casting (case-sensitive check)
search_title_3 = "moby"
is_present_3 = search_title_3 in main_library
print(f"Is {search_title_3} in {main_library}? -> {is_present_3}")



