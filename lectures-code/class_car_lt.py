class Car: 
  def __init__(self, model, year, price):
    """
    Initialize a new car instance
    """
    self.model = model
    self.year = year
    self.price = price
    
  def __str__(self):
    """Returns a user-friendly representation"""
    return f"{self.year} {self.model} (Price: ${self.price:,.0f})"
  
  def __lt__(self, other):
    """
    Defines the comparison logic for the less than operator (<).
    Returns true if the current car's price is strictly the other car's price
    """
    
    # Best practice: Check if the other object is an instance of the car class
    if not isinstance(other, Car):
      return NotImplemented
    # Core manipulation logic: is self.price < other.price
    return self.price < other.price
# Example Usage

car_a = Car("Honda Civic", 2024, 25000)
car_d = Car("Honda Civic", 2024, 25000)
car_b = Car("Toyota Corolla", 2024, 22000)
car_c = Car("Tesla Model 3", 2023, 40000)

print(f"Car A: {car_a}")
print(f"Car B: {car_b}")
print(f"Car C: {car_c}")



print("\n--- Greater Than (>) Comparison ---")
# Is Car C cheaper than Car B?
print(f"Car C < Car B? {car_c < car_b}") # 40000 < 22000 -> False
print(f"Car D < Car A? {car_d < car_a}") # 40000 < 22000 -> False

# Is Car C more expensive than Car A? (This relies on __lt__)
print(f"Car C > Car A? {car_c > car_a}") # 40000 > 25000 -> True

# Is Car B more expensive than Car A?
print(f"Car B > Car A? {car_b > car_a}") # 22000 > 25000 -> False