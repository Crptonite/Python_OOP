class MyClass:
    a = 5
    x = 6

    def __init__(self, x):
        self._x = x

    def method1(self):
        print(self.x)  # refers to the class variable 'x'

    @classmethod
    def method2(cls):
        print(cls.a)  # refers to the class variable 'a'


# Call class method
MyClass.method2()  # ✅ prints 5

# Create an object and call instance method
y = MyClass(10)
y.method1()         # ✅ prints 6 (the class variable, not _x)
