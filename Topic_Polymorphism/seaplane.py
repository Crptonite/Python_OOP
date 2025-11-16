class Seaplane:
  def swim(self):
    print("Airplane floating on water")
  def fly(self):
    print("Airplane flying to destination")
class Duck:
  def swim(self):
    print("Duck swimming in pond")
  def fly(self):
    print("Duck flying south")
class Fish:
  def swim(self):
    print("Fish swimming underwater")
  def fly(self):
    print("fish flying south")
#A function to call swim method 
def make_it_swim(obj):
  obj.swim()

def make_it_fly(obj):
  obj.fly()
sea_plane = Seaplane()
duck = Duck()
fish = Fish()
make_it_swim(sea_plane)
make_it_swim(duck)
make_it_swim(fish)
make_it_fly(sea_plane)
make_it_fly(duck)
make_it_fly(fish)