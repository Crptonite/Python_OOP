class Student:
    def __init__(self, title, name, score):
        self.title = title
        self.__name = name
        self.__score = score

    def get_name(self):
        return self.__name

    def set_name(self, name):
        if name.isalpha():
            self.__name = name
            return True

    def get_score(self):
        return self.__score

    def set_score(self, score):
        if 0 <= score <= 100:
            self.__score = score
            return True
        else:
            print("Score must be between 0 and 100 (inclusive)")


students = []

print("===== Create Students =====")
while True:
    stud_title = input("Enter Title (e.g. Mr, Ms): ")
    stud_name = input("Enter Student Name: ")
    stud_score = int(input("Enter Student Score: "))
    
    stud = Student(stud_title, stud_name, stud_score)
    students.append(stud)
    print("Student added successfully!")

    cont = input("Add another student? (y/n): ")
    if cont.lower() != "y":
        break

print("\n===== All Students =====")
for s in students:
    print(f"Title: {s.title}, Name: {s.get_name()}, Score: {s.get_score()}")
