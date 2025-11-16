class Teacher:
    def present(self):
        print("I am explaining the lesson.")

class Student:
    def present(self):
        print("I am presenting my project.")

class AIAssistant:
    def present(self):
        print("I am displaying slides automatically.")

def start_presentation(speaker):
    speaker.present()  # Duck typing — only cares that method exists
    
teacher = Teacher()
student = Student()
assistant = AIAssistant()

start_presentation(teacher)
start_presentation(student)
start_presentation(assistant)
