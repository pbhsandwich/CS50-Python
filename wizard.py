class Wizard:
    def __init__(self, name):
        if not name:
            raise ValueError("Missing name")
        self.name = name

class Student(Wizard): #establishes inheritance from Wizard class
    def __init__(self, name, house):
        super().__init__(name) # calls the "super" (or parent) class
        self.house = house # unique variable to Student


        ...


class Professor(Wizard): #establishes inheritance from Wizard class
    def __init__(self, name, subject):
        super().__init__(name) # calls the "super" (or parent) class
        self.subject = subject # unique variable for Professor


        ...

wizard = Wizard("Albus")
student = Student("Harry", "Gryffindor")
professor = Professor("Severus", "Defense against the dark arts")
