# main.py

from dog import Dog
from cat import Cat

def make_animal_speak(animal):
    # This function can work with ANY subclass of Animal
    print(animal.speak())

if __name__ == "__main__":
    dog = Dog()
    cat = Cat()

    make_animal_speak(dog)
    make_animal_speak(cat)
