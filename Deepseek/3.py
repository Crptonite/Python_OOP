class Teacher:
  def __init__(self, name, subject):
    self.name = name
    self.subject = subject
  def present(self):
      print(f"{self.name} is explaining the {self.subject} lesson.")


class Student:
    def present(self):
        print("I am presenting my project.")


class AIAssistant:
    def present(self):
        print("I am displaying slide automatically.")


def start_presentation(presenter):
    presenter.present()


# Example usage:
teacher = Teacher("Mr. Tan", "Math")
student = Student()
assistant = AIAssistant()

start_presentation(teacher)
start_presentation(student)
start_presentation(assistant)
