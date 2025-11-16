class Student:
  def __init__(self, sid, deptid):
    self.sid = sid
    self.deptid = deptid
  def get_info(self):
    return f"StudentID: {self.sid} Department ID: {self.deptid}"

class Faculty:
  def __init__(self, eid, deptid):
    self.eid = eid
    self.deptid = deptid
  def get_info(self):
    return f"Employee ID: {self.eid}, Department ID: {self.deptid}"

class PhDStudent(Student, Faculty):
  def __init__(self, sid, eid, deptid):
    Student.__init__(self, sid, deptid)
    Faculty.__init__(self, eid, deptid)
  def get_info(self):
    return f"StudentID:{self.sid} EmployeeID:{self.eid} DepartmentID:{self.deptid}"
  
p = PhDStudent(101, 555, 42)
print(Student.get_info(p))
print(Faculty.get_info(p))
print(p.get_info())