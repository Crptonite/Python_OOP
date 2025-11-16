class A:
    def __init__(self):
        self.__secret = 42

a = A()
print(a._A__secret)        # 42  (name-mangling)
# or using getattr
print(getattr(a, "_A__secret"))


class A:
    def __init__(self, a, b, c="zzz"):
        self.a = a
        self.b = b
        self.c = c
        print(f"A init: a={self.a}, b={self.b}, c={self.c}")

class B(A):
    def __init__(self):
        super().__init__("11", "22", "33")   # call parent constructor
        print("B init: Finished calling A")


# Test
obj = B()
