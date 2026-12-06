# all of the syntax in python pretty much maps to some dunder

class DatabaseConnection:
    def __init__(self, db_name):
        self.name = db_name
        self.connected = False

    def __enter__(self):
        self.connected = True
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.connected = False


# Code inside a class body executes immediately while Python is still
# building the class —before DatabaseConnection even exists as a name
# with recognizes only enter and exit
with DatabaseConnection("example.db") as connection:
    print("connected to database : {}".format(connection.connected))

# why is connected true, even when enter hasnt been called?
# 1. Entering with automatically triggers __enter__(),
# which sets self.connected = True and returns self.
# 2. Exiting with (as soon as the indented block finishes) automatically
# triggers __exit__(), which sets self.connected = False again.



# Iterable, for loop iter method
class Countdown:
    def __init__(self, start):
        self.current = start

    def __iter__(self):
        return self

    def __next__(self):
        value = self.current
        if self.current > 0:
            self.current -= 1
            return value
        else:
            raise StopIteration

for number in Countdown(5):
    print(number)
