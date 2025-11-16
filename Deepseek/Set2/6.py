class SoundMaker:
  def make_sound(self):
    raise NotImplementedError('Subclasses must implement make_sound')

class Dog(SoundMaker):
  def make_sound(self):
    return "Woof! Woof!"

class Cat(SoundMaker):
  def make_sound(self):
    return "Meow!"

class Bird(SoundMaker):
  def make_sound(self):
    return "Chirp! Chirp!"
class Car(SoundMaker):
  def make_sound(self):
    return "Vroom! Vroom!"

def make_them_speak(sound_makers):
    for maker in sound_makers:
      print(maker.make_sound())
animals = [Dog(), Cat(), Bird(), Car()]
make_them_speak(animals)