# why dunder main?
def main():
    print("Hello Python")

if __name__ == "__main__":
    main()


# Python provides a special variable called __name__.
# It has two important behaviours:
# - When you execute a Python file directly, __name__ becomes "__main__".
# - When another Python file imports it, __name__ becomes the module's name.


str1 = "hello"
str2 = "world"
# these are objects, everything is an object
# even int, function are objects

x = 10
print(type(x))
print(type(str1))


# Dunder methods
# examples : __len__(), __add__(), __init__(), __del__()
str = str1 + str2
print("here + maps to a dunder method : __add__")
str = str1.__add__(str2)
print(str)


# pass is a null statement that does nothing when executed.
def do_nothing():
    pass


class Rect:
    def __init__(self, x, y):
        self.x = x
        self.y = y


class Counter:
    def __init__(self):
        self.value = 0

    def count_up(self):
        self.value += 1

    def count_down(self):
        self.value -= 1

    def __str__(self):
        return "value = {}".format(self.value)

    def __add__(self, other):
        if isinstance(other, Counter):
            return self.value + other.value
        raise Exception("Not a counter")

    def __repr__(self):
        return "always implement repr for debugging value = {}".format(self.value)



count_1 = Counter()
count_2 = Counter()

"""
Why if hasattr(count_1, "__str__"): doesnt work?
Because hasattr(count_1, "__str__") searches the entire inheritance chain (MRO), 
not just the Counter class. Every class implicitly inherits from the built-in base 
class object. That base object class already defines a default __str__ method 
(which is what outputs the <__main__.Counter object at 0x...> memory address string).

Check in dict
"""

if "__str__" in Counter.__dict__:
    print("__str__ present, will print value :", count_1)
else:
    print("without __str__ will print the metadata : ", count_1)

print(repr(count_1))
print(count_1 + count_2) # throws error, need to override __add__?

"""
But count_1 + 2 will cause issues, for these cases, check type
"""

try:
    print(count_1 + 2)
except Exception:
    print("Exception occurred :: addition supports only objects of type Counter")
