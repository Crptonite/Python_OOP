class User:
  def __init__(self):
    self.__password = None
  @property
  def password(self):
    raise AttributeError("Password is write-only")
  @password.setter
  def password(self, new_password):
    if len(new_password) < 6:
      raise ValueError("Password must be at least 6 characters long.")
    self.__password = new_password
    print("Password set successfully")
u = User()
u.password = "secret123"
print(u.__dict__)
# print(u.password)