class Cart: 
  def __init__(self, owner):
    """
    Initializes the Cart with
    """
    self.owner = owner
    self.items = []
    
  def add_items(self, item_name):
    """
    Adds an item to the cart
    """
    self.items.append(item_name)
    print(f"{item_name} added to {self.items}")
  def remove_item(self, item_name):
    try: 
      self.items.remove(item_name)
    except ValueError:
      print(f"Error: [{item_name}] not found")
  def __len__(self):
    return len(self.items)
  def __bool__(self):
    return len(self.items) > 0
  def __str__(self):
    status = "is NOT empty" if self else "IS empty"
    return f"{self.owner}'s Cart"
  
empty_cart = Cart("Alice")
print(empty_cart)

if empty_cart:
  print("Test 1: Cart is NOT empty (Unexpected).")
else: 
  print("test1: Cart is correctly evaluated as False (empty)")

# Add an item
print("-" * 20)
full_cart = Cart("Bob")
full_cart.add_items("T-shirt")
print(full_cart)

# Evaluate the full cart
if full_cart:
  print("Test 2: Cart is correctly")
else:
    print("Test 2: Cart is NOT empty (Unexpected)")
          
# 3. Empty the cart again
print("-" * 20)
full_cart.remove_item("T-Shirt")
print(full_cart)
print(f"Final boolean check on Bob's cart: {bool(full_cart)}") # Explicitly calling bool()