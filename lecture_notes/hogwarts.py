
students = {
    "Hermione": "Gryffindor",
    "Harry": "Gryffindor",
    "Ron":" Gryffindor",
    "Draco": "Slytherin"
}

#print(students["Hermione"])
#print(students["Draco"])

for student in students:
    #this will iterate over the keys by default
    print(student, students[student], sep = ", ")

'''
for i in range(len(students)):
    print(i+1, students[i], sep = "")

'''
#houses = ["Gryffindor", "Gryffindor", "Gryffindor", "Slytherin"]

# dictionaries use curly braces

