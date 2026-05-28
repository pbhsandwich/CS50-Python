'''
object-oriented programming lecture
'''

'''
name = input("Name: ")
house = input("House: ")
print(f"{name} from {house}")
'''

# block
'''
def main():
    name = get_name()
    house = get_house()
    print(f"{name} from {house}")

def get_name():
    return input("Name: ")

def get_house():
    return input("House: ")


if __name__ == "__main__":
    main()
'''

# block
'''
def main():
    student = get_student()
    print(f"{student[0]} from {student[1]}")

def get_student():
    name = input("Name: ")
    house = input("House: ")
    return (name, house)
# this method returns a tuple. name, house returns a tuple. cannot change values in a tuple.
# Tuples are immutable (can't change values).
    #return [name, house] # this returns a list instead of a tuple

if __name__ == "__main__":
    main()
'''


# block
'''
def main():
    student = get_student()
    print(f"{student['name']} from {student['house']}")

def get_student():
    student = {} # initialize empty dict
    student["name"] = input("Name: ")
    student["house"] = input("House: ")
    return student # this method returns a dict

if __name__ == "__main__":
    main()
'''

# block
'''
def main():
    student = get_student()
    if student["name"] == "Padma":
        student["house"] = "Ravenclaw"
    print(f"{student['name']} from {student['house']}")

def get_student():
    name = input("Name: ")
    house = input("House: ")
    return {"name": name, "house": house}

if __name__ == "__main__":
    main()
'''
# block
'''
class Student: # a class defines a new data type
    ...
    # when you create a class, you're creating objects

def main():
    student = get_student()
    print(f"{student.name} from {student.house}")

def get_student():
    student = Student() # creates an object from the Student class
    student.name = input("Name: ")
    student.house = input("House: ")
    return student


if __name__ == "__main__":
    main()
'''
'''
# block
class Student: # a class defines a new data type
    def __init__(self, name, house):
        self.name = name
        self.house = house
    # when you create a class, you're creating objects

def main():
    student = get_student()
    print(f"{student.name} from {student.house}")


def get_student():
    name = input("Input: ")
    house = input("House: ")
    student = Student(name, house)
    return student


if __name__ == "__main__":
    main()
'''

'''
# block
class Student: # a class defines a new data type
    def __init__(self, name, house):
        # how to check for errors
        if not name: #if name is blank
            raise ValueError("Missing name")
        if house not in ["Gryffindor", "Hufflepuff", "Ravenclaw", "Slytherin"]:
            raise ValueError("Invalid House")
        self.name = name
        self.house = house
    # when you create a class, you're creating objects

def main():
    student = get_student()
    print(f"{student.name} from {student.house}")


def get_student():
    name = input("Name: ")
    house = input("House: ")
    return Student(name, house)



if __name__ == "__main__":
    main()
'''
# start at 1:03
'''
# block
class Student: # a class defines a new data type
    def __init__(self, name, house):
        # how to check for errors
        if not name: #if name is blank
            raise ValueError("Missing name")
        if house not in ["Gryffindor", "Hufflepuff", "Ravenclaw", "Slytherin"]:
            raise ValueError("Invalid House")
        self.name = name
        self.house = house
    # when you create a class, you're creating objects
    def __str__(self):
        return f"{self.name} from {self.house}"

def main():
    student = get_student()
    print(student)


def get_student():
    name = input("Name: ")
    house = input("House: ")
    return Student(name, house)



if __name__ == "__main__":
    main()
'''


'''
# block
import emoji
class Student: # a class defines a new data type
    def __init__(self, name, house, patronus):
        # how to check for errors
        if not name: #if name is blank
            raise ValueError("Missing name")
        if house not in ["Gryffindor", "Hufflepuff", "Ravenclaw", "Slytherin"]:
            raise ValueError("Invalid House")
        self.name = name
        self.house = house
        self.patronus = patronus # this doesn't have error checking
    # when you create a class, you're creating objects
    def __str__(self):
        return f"{self.name} from {self.house}"

    # functions inside a class are called methods
    def charm(self): # self is the default input for a method
        match self.patronus:
            case "Stag":
                return "stag emoji" # can replace with unicode
            case "Otter":
                return "otter emoji"
            case "Jack Russell terrier":
                return "dog emoji"
            case _:
                return "magic wand emoji"

def main():
    student = get_student()
    print("Expecto Patronum!")
    print(student.charm())


def get_student():
    name = input("Name: ")
    house = input("House: ")
    patronus = input("Patronus: ")
    return Student(name, house, patronus)



if __name__ == "__main__":
    main()
'''
'''
# block
# setters and getters
import emoji
class Student: # a class defines a new data type
    def __init__(self, name, house):
        # how to check for errors
        #if not name: #if name is blank
            #raise ValueError("Missing name")
        #if house not in ["Gryffindor", "Hufflepuff", "Ravenclaw", "Slytherin"]:
            #raise ValueError("Invalid House")
        self.name = name
        self.house = house # this also triggers the setter method
        #self.patronus = patronus # this doesn't have error checking for unavailable patroni
    # when you create a class, you're creating objects
    def __str__(self):
        return f"{self.name} from {self.house}"

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, name):
        if not name: # if no name
            raise ValueError("Missing name")
        self._name = name # the underscore

    #getter
    @property
    def house(self):
        return self._house
    #setter
    # this runs automatically when student.house = ________ is called
    @house.setter
    def house(self, house):
        if house not in ["Gryffindor", "Hufflepuff", "Ravenclaw", "Slytherin"]:
            raise ValueError("Invalid house")
        self._house = house # the underscore is convention since you're trying to avoid conflicting variables.

def main():
    student = get_student()
    #student.house = "Number Four, Privet Drive" # this triggers the setter
    print(student)


def get_student():
    name = input("Name: ")
    house = input("House: ")
    #patronus = input("Patronus: ")
    return Student(name, house)



if __name__ == "__main__":
    main()
'''

'''
# block
# setters and getters
import emoji
class Student: # a class defines a new data type
    def __init__(self, name, house):
        # how to check for errors
        #if not name: #if name is blank
            #raise ValueError("Missing name")
        #if house not in ["Gryffindor", "Hufflepuff", "Ravenclaw", "Slytherin"]:
            #raise ValueError("Invalid House")
        self.name = name
        self.house = house # this also triggers the setter method
        #self.patronus = patronus # this doesn't have error checking for unavailable patroni
    # when you create a class, you're creating objects
    def __str__(self):
        return f"{self.name} from {self.house}"


def main():
    student = get_student()
    #student.house = "Number Four, Privet Drive" # this triggers the setter
    print(student)


def get_student():
    name = input("Name: ")
    house = input("House: ")
    #patronus = input("Patronus: ")
    return Student(name, house)



if __name__ == "__main__":
    main()
# start 2:08
'''


# block
import emoji
class Student: # a class defines a new data type
    def __init__(self, name, house):
        # how to check for errors
        #if not name: #if name is blank
            #raise ValueError("Missing name")
        #if house not in ["Gryffindor", "Hufflepuff", "Ravenclaw", "Slytherin"]:
            #raise ValueError("Invalid House")
        self.name = name
        self.house = house # this also triggers the setter method
        #self.patronus = patronus # this doesn't have error checking for unavailable patroni
    # when you create a class, you're creating objects
    def __str__(self):
        return f"{self.name} from {self.house}"

    @classmethod
    def get(cls):
        name = input("Name: ")
        house = input("House: ")
        return cls(name, house)

def main():
    student = Student.get()
    print(student)


if __name__ == "__main__":
    main()
