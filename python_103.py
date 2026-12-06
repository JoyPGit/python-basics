# self is always passed

class InventoryItem:
    """A class to demonstrate operator overloading for inventory management"""

    def __init__(self, name, quantity):
        self.name = name
        self.quantity = quantity

    def __repr__(self):
        return "InventoryItem({}, {})".format(self.name, self.quantity)

    # Arithmetic operators
    def __add__(self, other):
        if isinstance(other, InventoryItem) and self.name == other.name:
            return InventoryItem(self.name, self.quantity + other.quantity)
        raise TypeError("Cannot add items of diff types")

    def __sub__(self, other):
        if isinstance(other, InventoryItem) and self.name == other.name:
            if self.quantity < other.quantity:
                return ValueError("Cannot subtract more than available quantity")
            return InventoryItem(self.name, self.quantity - other.quantity)
        raise TypeError("Cannot subtract items of diff types")

    def __mul__(self, factor):
        if isinstance(factor, (int, float)):
            return InventoryItem(self.name, self.quantity * factor)
        raise TypeError("factor must be int or float")

    # floor division is 2 slashes
    def __truediv__(self, divisor):
        if isinstance(divisor, (int, float)) and float != 0:
            return InventoryItem(self.name, self.quantity / divisor)

    # comparison operators
    def __eq__(self, other):
        if isinstance(other, InventoryItem):
            return self.name == other.name and self.quantity == other.quantity

    def __lt__(self, other):
        if isinstance(other, InventoryItem) and self.name == other.name:
            return self.quantity < other.quantity
        raise ValueError("Cannot compare items of diff types")

    def __gt__(self, other):
        if isinstance(other, InventoryItem) and self.name == other.name:
            return self.quantity > other.quantity
        raise ValueError("Cannot compare items of diff types")


# create some inventory items
item1 = InventoryItem("Apple", 50)
item2 = InventoryItem("Apple", 20)
item3 = InventoryItem("Orange", 30)

result_add = item1 + item2
print(result_add)

result_sub = item1 - item2
print(result_sub)

# ensure you catch the same error, TypeError
try:
    result_mul = item1 * item2
    print(result_mul)
except TypeError as ex:
    print("exception in multiplication")

# An unhandled exception immediately stops the entire program and skips all lines below it.
# here the multiplication should be with a number not another InventoryItem object, use try except

# TypeError: isinstance() arg 2 must be a type, a tuple of types, or a union
# The TypeError happens in your __lt__ and __gt__ methods because you wrote isinstance(self, other)
# instead of isinstance(other, InventoryItem).
result_gt =  item1 > item2
print(result_gt)

try:
    result_add_2 = item1 + item3
except TypeError as ex:
    print(ex)  # ex.getMessage is not required
    print("exception in addition of diff types")


# Exception catching 1
try:
    result_mul = item1 * item2
    print(result_mul)
except (TypeError, ValueError) as ex:
    print("exception caught in multiplication via specified errors")

# Exception catching 2
try:
    result_mul = item1 * item2
    print(result_mul)
except Exception as ex:
    print("exception caught in multiplication via super class")