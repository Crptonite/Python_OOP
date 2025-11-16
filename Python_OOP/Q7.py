def log_call(func):
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__}")
        return func(*args, **kwargs)
    return wrapper

class Greeter:
    @log_call
    def say_hello(self):
        print("Hello!")

# Create an instance and call the method
g = Greeter()
g.say_hello()
