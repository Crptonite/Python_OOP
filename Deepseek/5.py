class Dog:
  def speak(self):
    print("Woof!")

class Cat: 
  def speak(self):
    print("Meow!")

class Bird:
  def speak(self):
    print("Chirp!")

def make_sound(animal):
  animal.speak()

dog = Dog()
cat = Cat()
bird = Bird()

make_sound(dog)
make_sound(cat)
make_sound(bird)

