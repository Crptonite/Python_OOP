class Teacher:
    def present(self):
        print("I am explaining the lesson.")

class Student:
    def present(self):
        print("I am presenting my project.")

class AIAssistant:
    def present(self):
        print("I am displaying slides automatically.")

class Janitor:
    def clean(self):
        print("I am cleaning the classroom.")

def start_presentation(speaker):
    try:
        speaker.present()
    except AttributeError:
        print("Error: This object cannot present.")

# Main program
teacher = Teacher()
student = Student()
assistant = AIAssistant()
janitor = Janitor()

start_presentation(teacher)
start_presentation(student)
start_presentation(assistant)
start_presentation(janitor)
