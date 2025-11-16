class Dog:
    species = "Canine"

    @classmethod
    def show_species(cls):     # class method
        print(f"All dogs are {cls.species}")

Dog.show_species()   # works
dog1 = Dog()
dog1.show_species()  # also works
