from employee import Employee
from datetime import datetime

class Person: 
  def __init__(self, name, age):
    self.name = name
    self.age = age
  @classmethod
  def from_str(cls, s):
    name, age = s.split(',')
    return cls(name, int(age))
  @classmethod
  def from_dict(cls, d):
    return cls(d['name'], d['age'])
  @classmethod
  def from_employee(cls, emp):
    name = emp.first_name + ' ' + emp.last_name
    age = datetime.today().year - emp.birth_year
    return cls(name, age)
  def display(self):
    print('I am', self.name, self.age, 'years')
    