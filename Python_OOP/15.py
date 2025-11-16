class Phone:
 def __init__(self, brand, model):
  self.brand = brand
  self.model = model
 def show_info(self):
  return f"Phone: {self.brand} {self.model}"
 @staticmethod
 def validate_model(model_name):
  return model_name.isalnum()

# test program
phone_1 = Phone("Apple", "iPhone")
print(phone_1.show_info())
print(Phone.validate_model("iPhone17"))
print(Phone.validate_model("Galaxy!#@"))

class User:
    def __init__(self, username, age):
        # Validate before assigning
        if not User.validate_username(username):
            raise ValueError("Invalid username!")
        if not User.validate_age(age):
            raise ValueError("Invalid age!")

        self.username = username
        self.age = age

    def show_info(self):
        return f"User: {self.username}, Age: {self.age}"

    @staticmethod
    def validate_username(name):
        """
        Rules:
        - Must be 3–15 characters long
        - Only letters, numbers, underscore
        """
        try:
            if not (3 <= len(name) <= 15):
                return False
            for char in name:
                if not (char.isalnum() or char == "_"):
                    return False
            return True
        except Exception:
            return False

    @staticmethod
    def validate_age(age):
        """
        Rules:
        - Must be an integer
        - Between 13 and 120
        """
        try:
            if not isinstance(age, int):
                return False
            if not (13 <= age <= 120):
                return False
            return True
        except Exception:
            return False


# ----- TEST PROGRAM -----

print(User.validate_username("john_doe"))        # True
print(User.validate_username("bad name!"))       # False
print(User.validate_username("ab"))              # False (too short)
print(User.validate_username("this_is_too_long_username"))   # False

print(User.validate_age(20))                      # True
print(User.validate_age("twenty"))                # False
print(User.validate_age(5))                       # False (too young)

# Create a correct user
u = User("john_doe", 25)
print(u.show_info())
