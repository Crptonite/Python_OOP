class Vector:
    """
    A class representing a 2D vector.
    Supports addition (+) and scaling (multiplication *).
    """
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __repr__(self):
        """For printing/debugging."""
        return f"Vector({self.x}, {self.y})"

    def __add__(self, other):
        """Vector addition (v1 + v2)."""
        if isinstance(other, Vector):
            return Vector(self.x + other.x, self.y + other.y)
        return NotImplemented

    def __mul__(self, scalar):
        """
        Implements scaling the vector by a number (v * scalar).
        
        The coordinates are multiplied component-wise by the scalar.
        
        :param scalar: The number (int or float) to multiply the vector by.
        :return: A new Vector object with the scaled coordinates.
        """
        # Ensure the 'other' object is a number (int or float)
        if isinstance(scalar, (int, float)):
            new_x = self.x * scalar
            new_y = self.y * scalar
            return Vector(new_x, new_y)
            
        return NotImplemented
      
    def __truediv__(self, scalar):
      if not isinstance(scalar, (int, float)):
        return NotImplemented
      
      if scalar == 0:
        raise ZeroDivisionError("Cannot divide a vector by zero.")
      new_x = self.x /scalar
      new_y = self.y / scalar
      
      return Vector(new_x, new_y)
    

# --- Example Usage ---
# --- Example Usage ---

v = Vector(10, 20)
print(f"Original Vector (v): {v}")

# Perform division by 2
v_divided = v / 2 
print(f"v / 2 = {v_divided}") 

# Perform division by a float
v_float_divided = v / 4.5
print(f"v / 4.5 = {v_float_divided}")

# Example of a ZeroDivisionError (uncomment to test):
# v_error = v / 0