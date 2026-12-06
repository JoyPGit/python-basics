from Enemy import *

enemy = Enemy('Zombie', 2, 3)
# setting this doesn't crash as python creates new attribute
# even adding '__type_of_enemy = 'Ogre' makes the object now hold
# two separate variables:
# The original private one created by the class: _Enemy__type_of_enemy (holding 'Zombie')
# The new one you just created from the outside: __type_of_enemy (holding 'Ogre')
enemy.__type_of_enemy = 'Ogre'
print(enemy.__type_of_enemy)
enemy.talk()

