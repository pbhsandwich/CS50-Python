class Student:
    def __init__(self, name, house):
        self.name =  name
        self.house = house

def main():
    #name = get_name()
    #house = get_house()
    #name, house = get_student()
    student = get_student() # assign "student" object to "Student" class
    #if student["name"] == "Padma":
        #student["house"] = "Ravenclaw"
    #print(f"{name} from {house}")
    #if student[0] == "Padma":
        #student[1] = "Ravenclaw" # this doesn't work because you can't change tuple values (item assignment not allowed)
    print(f"{student.name} from {student.house}")

def get_student():
    # method 1:
    #student = {}
    #student["name"] = input("Name: ")
    #student["house"] = input("House: ")
    #return student

    #method 2:
    #name = input("Name: ")
    #house = input("House: ")
    #return {"name": name, "house": house}

    #method 3: Using classes
    #student = Student()
    #student.name = input("Name: ")
    #student.house = input("House: ")
    #return student

    #method 4:
    name = input("Name: ")
    house = input("House: ")
    return Student(name, house)
    #return student

    # Legacy methods
    #name = input("Name: ")
    #house = input("House: ")
    #return (name, house) # returns tuple with two values
    #return [name, house] # square brackets forces return of list instead of tuple


#def get_name():
    #return input("Name: ")
    #return name

#def get_house():
    #return input("House: ")

if __name__ == "__main__":
    main()
'''
# notes:
Tuples are immutable. Cannot index into them.

Class: things to define a data type. it's a primary feature of Object-Oriented Programming (OOP)


'''
