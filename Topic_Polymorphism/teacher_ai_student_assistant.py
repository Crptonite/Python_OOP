class Teacher:
  def present(self):
    print("I am explaining the lesson.")
class Student:
  def present(self):
    print("I am presenting my project")

class AIAssistant:
  def present(self):
    print("I am displaying slides automatically")
class Janitor: 
  def clean(self):
    print("I am cleaning the classroom")
def start_presentation(speaker):
  try:
    speaker.present()
  except AttributeError:
    print("Error: This object cannot present")
    
# Main program
student = Student()
teacher = Teacher()
janitor = Janitor()
assistant = AIAssistant()

start_presentation(teacher)
start_presentation(janitor)
