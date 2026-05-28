'''
# block
# imports
import random

class Hat:
    def __init__(self):
        self.houses = ["Gryffindor", "Hufflepuff", "Ravenclaw", "Slytherin"] # keep constants and lists near the top for reference.
    def sort(self, name):
        print(name, "is in", random.choice(self.houses))

hat = Hat()
hat.sort("Harry")
'''


# block
# imports
import random

class Hat:

    houses = ["Gryffindor", "Hufflepuff", "Ravenclaw", "Slytherin"] # This sets up houses as a class variable, a variable accessible to any functions in the class

    @classmethod
    def sort(cls, name):
        print(name, "is in", random.choice(cls.houses))

# hat = Hat() # not needed when using classmethod
Hat.sort("Harry")
# This is the coding stuff I need for the next homework problem
