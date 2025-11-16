class Employee:
  def __init__(self, name, salary, project):
    # data members
    self.name = name 
    self.salary = salary
    self.project = project
  def show(self):
    # accessing public data member
    print("Name: ", self.name, 'Salary: ', self.salary)
    
    # method
    def work(self):
      print(self.name, "is working on", self.project)

# creating object of a class
emp = Employee('Jessa', 8000, 'NLP')