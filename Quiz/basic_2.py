# 🧠 Expert-Level MCQs: Classes × Loops × Inheritance
class A:
  count = 0
  def __init__(self):
    for i in range(3):
      A.count += 1
a1 = A()
a2 = A()
print(A.count)

class Base():
  count = 1
class Derived(Base):
  def __init__(self):
    for i in range(2):
      self.count += 1

d = Derived()
print(Base.count, d.count)

class X:
  val = 5
class Y(X):
  def modify(self):
    for _ in range(1, 2):
      X.val += 1
    self.val += 1

y = Y()
y.modify()
print(X.val, y.val)

class A:
  def __init__(self):
    data = 0
  def inc(self, n):
    while n > 0:
      A.data += 1
      n -= 1
class B(A):
  def inc(self, n):
    for _ in range(n):
      A.data += 2
      
A().inc(2)
B().inc(2)
print(A.data) 
print(B.data)

