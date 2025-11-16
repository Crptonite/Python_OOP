# Create an abstract class Shape with an abstract method area(). Derive Circle and Square classes and implement area().

from abc import ABC, abstractmethod
import math

class Shape(ABC):
  @abstractmethod
  def area(self):
    pass
  
class Circle(Shape):
  def __init__(self, radius):
    self.radius = radius
  def area(self):
    return math.pi * (self.radius ** 2)

class Square(Shape):
  def __init__(self, side):
    self.side = side
  def area(self):
    return self.side ** 2

print(Circle(5).area())  # Output: 78.53981633974483
print(Square(4).area())  # Output: 16

class Animal(ABC):
  @abstractmethod
  def make_sound(self):
    pass

class Dog(Animal):
  def make_sound(self):
    return "Woof!"
  
class Cat(Animal):
  def make_sound(self):
    return "Meow!"

for a in [Dog(), Cat()]:
  print(a.make_sound())

# Vehicle abstract class with start_engine() method. Implement Car and Motorcycle classes.

class Vehicle(ABC):
  @abstractmethod
  def start_engine(self):
    pass
  
  
class Car(Vehicle):
  def start_engine(self):
    return "Car engine started."

class Motorcycle(Vehicle):
  def start_engine(self):
    return "Motorcycle engine started."

for v in [Car(), Motorcycle()]:
  print(v.start_engine())
  
# Appliance 

class Appliance(ABC):
  @abstractmethod
  def turn_on(self):
    pass
  @abstractmethod
  def turn_off(self):
    pass

class Fan(Appliance):
  def turn_on(self):
    return "Fan spinning."
  def turn_off(self):
    return "Fan stopped."

class Light(Appliance):
  def turn_on(self):
    return "Light is on."
  def turn_off(self):
    return "Light is off."
  
for a in [Fan(), Light()]:
  print(a.turn_on())
  print(a.turn_off())
  
# Employee abstract class with calculate_salary() method. Implement FullTimeEmployee and PartTimeEmployee classes.

class Employee(ABC):
  @abstractmethod
  def calculate_salary(self):
    pass

class Manager(Employee):
  def calculate_salary(self):
    return 80000

class Engineer(Employee):
  def calculate_salary(self):
    return 70000

for e in [Manager(), Engineer()]:
  print(e.calculate_salary())
  
# Bird
class Bird(ABC):
  @abstractmethod
  def fly(self):
    pass
  @abstractmethod
  def make_sound(self):
    pass
class Eagle(Bird):
  def fly(self):
    return "Eagle soars high."
  def make_sound(self):
    return "Screech!"

class Parrot(Bird):
  def fly(self):
    return "Parrot flutters."
  def make_sound(self):
    return "Squawk!"
  
for b in [Eagle(), Parrot()]:
  print(b.fly(), b.make_sound())

#7 PaymentMethod
class PaymentMethod(ABC):
  @abstractmethod
  def pay(self, amount):
    pass
class CreditCard(PaymentMethod):
  def pay(self, amount):
    return f"Paid ${amount} using Credit Card."

class PayPal(PaymentMethod):
  def pay(self, amount):
    return f"Paid ${amount} using PayPal"

for p in [CreditCard(), PayPal()]:
    print(p.pay(100))
    

class Device(ABC):
  @abstractmethod
  def connect(self):
    pass
class Smartphone(Device):
  def connect(self):
    return "Smartphone connected to Wi-Fi."

class Laptop(Device):
  def connect(self):
    return "Laptop connected to Ethernet."

for d in [Smartphone(), Laptop()]:
  print(d.connect())

# Instrument
class Instrument(ABC):
  @abstractmethod
  def play(self):
    pass

class Guitar(Instrument):
  def play(self):
    return "Streaming the guitar strings."
class Piano(Instrument):
  def play(self):
    return "Playing the piano keys."
for i in [Guitar(), Piano()]:
  print(i.play())
  
# 10 Shapes 3D
class Shape3D(ABC):
  @abstractmethod
  def volume(self):
    pass

class Sphere(Shape3D):
  def __init__(self, radius):
    self.radius = radius
  def volume(self):
    return (4/3) * math.pi * (self.radius ** 3)

class Cube(Shape3D):
  def __init__(self, side):
    self.side = side
  def volume(self):
    return self.side ** 3

print(Cube(3).volume())  # Output: 27
print(Sphere(2).volume())  # Output: 33.510321638291


# 
class BankAccount(ABC):
  def __init__(self, balance=0):
    self.balance = balance
  @abstractmethod
  def deposit(self, amount):
    pass
  @abstractmethod
  def withdraw(self, amount):
    pass

class SavingsAccount(BankAccount):
  def deposit(self, amount):
    self.balance += amount
    return f"Savings Account: Deposited ${amount}."
  def withdraw(self, amount):
    if amount > self.balance:
      return "SavingsAccount: Insufficient funds."
    else:
      self.balance -= amount
      return f"SavingsAccount: Withdrawn ${amount}."
    
class CurrentAccount(BankAccount):
  def deposit(self, amount):
    self.balance += amount
    return f"Current Account: Deposited ${amount}."
  def withdraw(self, amount):
    if amount <= self.balance:
      self.balance -= amount
      return f"CurrentAccount: Withdrawn ${amount}."
    else:
      return "CurrentAccount: Insufficient funds."
print(SavingsAccount().deposit(500))
print(CurrentAccount().withdraw(200))