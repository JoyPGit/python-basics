class Enemy:
    #
    # type_of_enemy: str
    # health_points: int = 10
    # attack_damage: int = 1

    # not prefixing with self makes these local vars scoped to init and throw
    # AttributeError: 'Enemy' object has no attribute 'type_of_enemy'

    # Python uses a convention called name mangling using a double underscore
    # prefix(__) to make variables private
    # and protect them from outside access.
    def __init__(self, a, b, c):
        self.__type_of_enemy = a
        self.health_points = b
        self.attack_damage = c

    # when dealing with an object inside class file, need self
    # similar to this

    # as name has been mangled, need to use '__type_of_enemy'
    def talk(self):
        print(f"I am an enemy of type {self.__type_of_enemy}, {self.health_points} points  and attack_damage of"
              f" {self.attack_damage}")