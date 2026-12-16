from curses.ascii import islower, isupper


def spam():
    global eggs
    eggs = 'spam'
    print(f"global var can be changed outside; eggs are {eggs}")

spam()
eggs = 'not spam'
print(f"eggs are {eggs}")


def divide_check(number):
    try:
        return 42/number
    except ZeroDivisionError as e:
        print(e)

print(divide_check(10))
print(divide_check(0)) # returns None
# In Python, functions that finish without an explicit return
# automatically return None.

# list is similar to array
list = ['apple', 'banana', 'mango', 'grape', 'pineapple']
print(list[0:4]) # include 0 exclude 4
list2 = list[:] # copy of list
print(list2)


a = [1, 2, 3]
b = ['a', 'b', 'c']
print(type(a + b))
print(a + b)


supplies = ['pen', 'paper', 'stapler', 'binder']
for i in range(len(supplies)):
    print(f"item at index {i} is {supplies[i]}")

# zip to iterate over multiple lists
prices = [12, 14, 98]
for a, b in zip(supplies, prices):
    print(f"price of item {a} is {b}")


print('pen' in supplies)
print('pap' in supplies)

print(supplies.index('binder'))

supplies.append('file cabinet')
print(supplies)
supplies.remove('stapler')
print(supplies)

supplies.sort()
print(supplies)

supplies.sort(reverse=True)
print(supplies)
print(sorted(supplies)) # check if new list is returned



## tuples
eggs = ('hello', 42.5, 0)
print(eggs[0])

# TODO convert to list and vice versa

# Dictionary key value pairs
myCat = {"size" : "large", "color" : "blue"}
print("get by key size :", myCat["size"])
for v in myCat.keys():
    print(v)
print("can use keys, values and items")

# to check for existence
print("blue" in myCat.values())
print("size" in myCat.keys())

# if no key, pass default
picnic_items = {'apples' : 5, 'cups': 2}
print(f"I am bringing cups {picnic_items.get('cups', 0)}")
print(f"I am bringing eggs {picnic_items.get('eggs', 0)}")

# add keys if not present
if 'sandwiches' not in picnic_items:
    picnic_items['sandwiches'] = 1

print(picnic_items)
picnic_items.setdefault('sandwiches', 3)
if  'sandwiches' in picnic_items:
    print(f"picnic items already has {picnic_items['sandwiches']} sandwiches")
else:
    picnic_items['sandwiches'] = 3
print(picnic_items)

picnic_items['sandwiches'] += 1
print(picnic_items)


# sets cant ahve duplicates
s = {1, 2, 3}
t = set([1, 2, 3])
print(t)

t.add(4)
# remove, discard -> same as remove, no exception if absent
t.remove(3)
print(t)
t.discard(3)

# intersection, difference


# for updating all els in set
u = [i-1 for i in t]
print(u)

v = [i.upper() for i in picnic_items.keys()]
print(v)



# string
# islower(), isupper(), startswith(), endswith()
# .join(), .split()
#.strip()

# __name__ == __main__