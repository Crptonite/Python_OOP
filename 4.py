class Student:
    def __init__(self, name, grade):
        self.name = name
        self.__grade = grade

    def show_info(self):
        print(f"Name: {self.name}")
        print(f"Grade: {self.__grade}")
        
        
# creating two Student objects
student1 = Student("Kristabelle", "A")
student2 = Student("Miracast", "B")

# displaying their information
student1.show_info()
student2.show_info()
