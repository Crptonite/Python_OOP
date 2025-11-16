class LivingThing:
    def __init__(self, name, lifespan):
        self.name = name
        self.lifespan = lifespan
        self.is_alive = True
    
    def die(self):
        self.is_alive = False
        return f"{self.name} has died"
    
    def breathe(self):
        return f"{self.name} is breathing"

class Animal(LivingThing):
    def __init__(self, name, lifespan, diet):
        super().__init__(name, lifespan)
        self.diet = diet  # carnivore, herbivore, omnivore
    
    def move(self):
        return f"{self.name} is moving"
    
    def eat(self):
        return f"{self.name} is eating ({self.diet})"

class Mammal(Animal):
    def __init__(self, name, lifespan, diet, gestation_period):
        super().__init__(name, lifespan, diet)
        self.gestation_period = gestation_period
        self.has_fur = True
        self.warm_blooded = True
    
    def give_birth(self):
        return f"{self.name} gives birth after {self.gestation_period} months"
    
    def produce_milk(self):
        return f"{self.name} is producing milk for young"

class Dog(Mammal):
    def __init__(self, name, lifespan, breed):
        super().__init__(name, lifespan, "carnivore", 2)
        self.breed = breed
        self.species = "Canis familiaris"
    
    def bark(self):
        return f"{self.name} says: Woof!"
    
    def fetch(self):
        return f"{self.name} is fetching the ball"

class Labrador(Dog):
    def __init__(self, name, color="yellow"):
        super().__init__(name, 12, "Labrador Retriever")
        self.color = color
        self.retrieving_ability = "excellent"
    
    def swim(self):
        return f"{self.name} is swimming happily"
    
    def retrieve(self, item):
        return f"{self.name} retrieves the {item} perfectly"

class Cat(Mammal):
    def __init__(self, name, lifespan, breed):
        super().__init__(name, lifespan, "carnivore", 2)
        self.breed = breed
        self.species = "Felis catus"
    
    def meow(self):
        return f"{self.name} says: Meow!"
    
    def purr(self):
        return f"{self.name} is purring contently"

class Siamese(Cat):
    def __init__(self, name):
        super().__init__(name, 15, "Siamese")
        self.point_coloration = True
        self.blue_eyes = True
    
    def vocalize(self):
        return f"{self.name} is very talkative!"
    
    def be_elegant(self):
        return f"{self.name} moves with graceful elegance"

class Bird(Animal):
    def __init__(self, name, lifespan, diet, wingspan):
        super().__init__(name, lifespan, diet)
        self.wingspan = wingspan
        self.can_fly = True
        self.has_feathers = True
    
    def fly(self):
        if self.can_fly:
            return f"{self.name} is flying through the air"
        return f"{self.name} cannot fly"
    
    def lay_eggs(self):
        return f"{self.name} laid eggs in a nest"

class Parrot(Bird):
    def __init__(self, name, lifespan, species):
        super().__init__(name, lifespan, "herbivore", 20)
        self.species = species
        self.can_talk = True
    
    def speak(self, phrase):
        if self.can_talk:
            return f"{self.name} says: {phrase}"
        return f"{self.name} cannot talk"
    
    def crack_nuts(self):
        return f"{self.name} is cracking nuts with its strong beak"

class AfricanGrey(Parrot):
    def __init__(self, name):
        super().__init__(name, 60, "African Grey")
        self.intelligence = "very high"
        self.gray_feathers = True
        self.red_tail = True
    
    def solve_puzzle(self):
        return f"{self.name} is solving a complex puzzle"
    
    def mimic_sounds(self):
        return f"{self.name} is perfectly mimicking household sounds"

class Reptile(Animal):
    def __init__(self, name, lifespan, diet):
        super().__init__(name, lifespan, diet)
        self.cold_blooded = True
        self.has_scales = True
    
    def bask(self):
        return f"{self.name} is basking in the sun"
    
    def shed_skin(self):
        return f"{self.name} is shedding its skin"

class Snake(Reptile):
    def __init__(self, name, lifespan, species, venomous=False):
        super().__init__(name, lifespan, "carnivore")
        self.species = species
        self.venomous = venomous
        self.legs = 0
    
    def slither(self):
        return f"{self.name} is slithering silently"
    
    def constrict(self):
        if not self.venomous:
            return f"{self.name} is constricting its prey"
        return f"{self.name} uses venom instead of constriction"

class Plant(LivingThing):
    def __init__(self, name, lifespan, height):
        super().__init__(name, lifespan)
        self.height = height
        self.undergoes_photosynthesis = True
    
    def photosynthesize(self):
        return f"{self.name} is converting sunlight to energy"
    
    def absorb_water(self):
        return f"{self.name} is absorbing water through roots"

class FloweringPlant(Plant):
    def __init__(self, name, lifespan, height, flower_color):
        super().__init__(name, lifespan, height)
        self.flower_color = flower_color
        self.produces_flowers = True
    
    def bloom(self):
        return f"{self.name} is blooming with {self.flower_color} flowers"
    
    def produce_seeds(self):
        return f"{self.name} is producing seeds for reproduction"

class Rose(FloweringPlant):
    def __init__(self, name, color="red", has_thorns=True):
        super().__init__(name, 7, 1.5, color)  # 7 years avg lifespan, 1.5m height
        self.has_thorns = has_thorns
        self.fragrance = "sweet"
    
    def release_fragrance(self):
        return f"{self.name} releases a {self.fragrance} fragrance"
    
    def get_cut(self):
        if self.has_thorns:
            return "Ouch! Watch out for thorns!"
        return "This rose is thornless and safe to handle"

class Organism:
    def __init__(self, name, domain):
        self.name = name
        self.domain = domain
        self.is_microscopic = False
    
    def metabolize(self):
        return f"{self.name} is carrying out metabolism"
    
    def reproduce(self):
        return f"{self.name} is reproducing"

class Eukaryote(Organism):
    def __init__(self, name, kingdom):
        super().__init__(name, "Eukarya")
        self.kingdom = kingdom
        self.has_nucleus = True
        self.has_organelles = True
    
    def undergo_mitosis(self):
        return f"{self.name} is undergoing cell division (mitosis)"

class Fungi(Eukaryote):
    def __init__(self, name, habitat):
        super().__init__(name, "Fungi")
        self.habitat = habitat
        self.decomposer = True
    
    def decompose(self, material):
        return f"{self.name} is decomposing {material}"
    
    def release_spores(self):
        return f"{self.name} is releasing spores into the air"

class Mushroom(Fungi):
    def __init__(self, name, cap_color, edible=True):
        super().__init__(name, "forest")
        self.cap_color = cap_color
        self.edible = edible
        self.has_stem = True
        self.has_gills = True
    
    def grow(self):
        return f"{self.name} is growing rapidly in moist conditions"
    
    def check_edibility(self):
        if self.edible:
            return f"{self.name} is edible and delicious"
        return f"WARNING: {self.name} is poisonous! Do not eat!"

class Portobello(Mushroom):
    def __init__(self, name="Portobello", size="large"):
        super().__init__(name, "brown", True)
        self.size = size
        self.meaty_texture = True
        self.culinary_uses = ["grilling", "stuffed", "sautéed"]
    
    def grill(self):
        return f"Grilling {self.name} brings out its meaty flavor"
    
    def describe_uses(self):
        return f"{self.name} is excellent for: {', '.join(self.culinary_uses)}"
      
      
# Creating instances and demonstrating inheritance
buddy = Labrador("Buddy", "chocolate")
print(buddy.bark())           # From Dog class
print(buddy.swim())           # From Labrador class  
print(buddy.give_birth())     # From Mammal class
print(buddy.breathe())        # From LivingThing class

cleo = Siamese("Cleo")
print(cleo.vocalize())        # From Siamese class
print(cleo.purr())            # From Cat class

grey = AfricanGrey("Einstein")
print(grey.speak("Hello there!"))  # From Parrot class
print(grey.fly())                  # From Bird class

rose = Rose("Crimson Beauty", "deep red")
print(rose.bloom())               # From FloweringPlant class
print(rose.photosynthesize())     # From Plant class

portobello = Portobello()
print(portobello.decompose("dead leaves"))  # From Fungi class
print(portobello.grill())                   # From Portobello class