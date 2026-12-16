import random

if 10 == "10":
    print("a")
elif "bag" > "apple":
    print("b")

revenue = 50
print("type of var revenue : ", type(revenue))
print(revenue)
revenue = "Hi there"
print("var revenue reassigned : ", revenue)
revenues = [10, 20, 30]
print(revenues)

# how many datatypes are there in python
message = """
Hello world in multi
lines
"""
print(message)
print(message[:3])  # by default starts from index 0 and excludes index 3
print("split by space")
for split_string in message.split(" "):
    print(split_string)
print(split_string)
print(split_string[2])
#why print l?

value = 40
if value > 40:
    print('revenue > 40')
elif value < 40:
    print('revenue < 40')
else:
    print('revenue == 40')

age = 22
print("child" if age < 18 else "adult")
# single line if else
message = "Eligible" if age > 18 else "Not eligible"
print(message)

# and, or, not
print("and, or, not")
high_income = True
low_income = True
good_credit = True
bad_credit = True
student = True


if low_income and bad_credit and student:
    print('not eligible')
elif good_credit and high_income:
    print('high income')
if (good_credit or bad_credit):
    print('ambiguous')
    print("b")
else:
    print("c")

print("LOOPS")
for revenue in revenues:
    print(revenue)

for number in range(3):
    print("Attempt", number + 1, "." * (number + 1))
    print(f"number is {number}")
    print("formatted number is {}".format(number))

for number in range(1, 11, 2):
    print("Attempt with step", number, "." * (number))

print("for else loop")
successful = False
for num in range(1, 11):
    if successful:
        break
else:
    print("no issue, loop ran successfully")

print("random nos, import random")
for i in range(5):
    print(random.randint(1, 10))

print("while loop")
number = 10
while number > 0:
    number = number // 2
    print(number)

spam = 0
while spam < 5:
    print(f"Hello {spam}")
    spam = spam + 1

print("methods")


def run(number):
    if number % 2 == 0:
        print("even")


run(2)
print(run(2))  # None returned by default saa no reyurn value

print("Exceptions")


def box_print(symbol, width, height):
    if len(symbol) != 1:
        raise Exception("Invalid symbol")
    if width <= 2:
        raise Exception("Invalid width")
    if height <= 2:
        raise Exception("Invalid height")
    print(symbol * width)


print("try except")
for sym, w, h in (('*', 1, 2), ('X', 3, 4), ('O', 10, 4)):
    try:
        box_print(sym, w, h)
    except Exception as ex:
        print(ex)

print("lambda")


def add(x, y):
    return x + y


print(add(1, 5))

add_lambda = lambda x, y: x + y
print(add_lambda(1, 5))

# which is x and which is n? how are they passed
# make_adder returns a method
def make_adder(n):
    return lambda x: x + n


print("make adder", make_adder(4)(2))
print((make_adder(3)(2)) + make_adder(5)(2))


# all args can be packed into one via *args
def fruits(*args):
    for arg in args:
        print(arg)


fruits("apple", "banana", "cherry")


# kw_args -> short for keyword args -> represents key value **args
# keyword argument names in a function call must be valid Python variable identifiers—they cannot start with a digit,
# and same key isn't allowed all can't be `name`
def fruits_kw(**kw_args):
    for key, value in kw_args.items():
        print("{}: {}".format(key, value))


fruits_kw(first="apple", second="banana", third="cherry")


# for numeric keys
def fruits_dict(items: dict[int, str]):
    for key, value in items.items():
        print(f"{key}: {value}")


fruits_dict({0: "apple", 1: "banana", 2: "cherry"})

print("dictionary similar to key value pair")
user = {"name": "Aarav", "role": "Staff AI Engineer", "years_exp": 10}
print("pick by key : 'role' ", user["role"])  # Staff AI Engineer

spam = ['cat', 'bat', 'rat', 'elephant']
print(spam[1])
spam[2] = spam[1]
print(spam)

list1 = ['a', 'b', 'c']
list2 = [1, 2, 3]
list3 = list1 + list2
print(list3)
list3 = list3 * 3
print(list3)

print(list1.index('b'))


def findIndex(arg):
    try:
        print(list1.index(arg))
    except Exception as ex:
        print("exception")


findIndex('ab')

list1.insert(4, 'd')
print(list1)
list1.remove('d')
print(list1)
list1.sort(reverse=True)
print(list1)

print(tuple(['cat', 'bat', 'rat', 'elephant']))

print("string cast", str(1.7))
print("integer cast", int(1.7))
print(2 + 2 == 4 and not 2 + 2 == 5 and 2 * 2 == 4)
