import json

class Employee:
    def __init__(self, emp_id, name):
        self.emp_id = emp_id
        self.name = name
        self.salaries = {}
        
    def add_salary(self, month, amount):
        self.salaries[month] = amount
        
    def total_salary(self):
        return sum(self.salaries.values())
    
    def to_dict(self):
        return {
            "Employee_ID": self.emp_id,
            "Name": self.name,
            "Salaries": self.salaries
        }


class Company:
    def __init__(self):
        self.employees = {}
        
    def add_employee(self, emp):
        self.employees[emp.emp_id] = emp
        
    def add_salary(self, emp_id, month, amount):
        if emp_id in self.employees:
            self.employees[emp_id].add_salary(month, amount)
            
    def highest_earning_employee(self):
        if not self.employees:
            return None
        return max(self.employees.values(), key=lambda e: e.total_salary()).name

    def save_to_json(self, filename):
        data = {eid: emp.to_dict() for eid, emp in self.employees.items()}
        with open(filename, "w") as f:
            json.dump(data, f, indent=4)
        print(f"Data saved to {filename}")


if __name__ == "__main__":
    c = Company()
    
    e1 = Employee(1, "Alice")
    e1.add_salary("Jan", 3000)
    e1.add_salary("Feb", 3500)
    c.add_employee(e1)
    
    e2 = Employee(2, "Bob")
    e2.add_salary("Jan", 4000)
    c.add_employee(e2)
    
    c.save_to_json("employees.json")
