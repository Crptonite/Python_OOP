# Polymorphism means “many forms.”
# In object-oriented programming (OOP), it allows different classes to be treated through the same interface — you can call the same method name on different objects, and each object can behave differently.
class Dog:
    def speak(self):
        return "Woof!"

class Cat:
    def speak(self):
        return "Meow!"

class Cow:
    def speak(self):
        return "Moo!"

# Polymorphism in action
animals = [Dog(), Cat(), Cow()]

# for animal in animals:
#     print(animal.speak())

def make_it_speak(animal):
    print(animal.speak())

make_it_speak(Dog())  # Woof!
make_it_speak(Cat())  # Meow!
