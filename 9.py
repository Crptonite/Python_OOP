class Dog:
    def __init__(self, name):
        self.__name = name

    @property
    def name(self):           # getter
        return self.__name

    @name.setter
    def name(self, new_name): # setter
        if new_name != "":
            self.__name = new_name

dog1 = Dog("Buddy")
print(dog1.name)      # calls getter → Buddy
dog1.name = "Rocky"   # calls setter
print(dog1.name)      # Rocky
