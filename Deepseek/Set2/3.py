class Matrix:
  def __init__(self, data):
    if not all(len(row) == len(data[0]) for row in data):
      raise ValueError("All rows must have the same length")
  def __add__(self, other):
    if self.rows != other.rows or self.cols != other.cols:
      raise ValueError("Matrices must have same dimensions")
    
    result = [
      [self.data[i][j] + other.data[i][j] for j in range(self.cols)]
      for i in range(self.rows)
    ]
    return Matrix(result)
  def __mul__(self, other):
    if self.cols != other.rows:
      raise ValueError("Columns of first must equal rows of second")
    result = [
      [
        sum(self.data[i][k] * other.data[k][j] for k in range(self.cols))
      ]
      for j in range(other.cols)
    ]
    return Matrix(result)
  def __str__(self):
    return '\n'.join([' '.join(map(str, row)) for row in self.data])

# Test
m1 = Matrix([[1, 2], [3, 4]])
m2 = Matrix([[5, 6], [7, 8]])
print("Addition:")
print(m1 + m2)
print("\n Multiplication")
print(m1 * m2)
