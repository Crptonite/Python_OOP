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

# --- Example Usage ---

v1 = Vector(2, 5)

print(f"Original Vector (v1): {v1}")

# Scale the vector by 3 using the overloaded '*' operator
v_scaled = v1 * 3 

print(f"\nv1 * 3 = {v_scaled}")

# Example with float scalar
v_half = v1 * 0.5
print(f"v1 * 0.5 = {v_half}")