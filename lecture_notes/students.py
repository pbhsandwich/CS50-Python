'''
with open("students.csv") as file:
    for line in file:
        row = line.rstrip().split(",")
        print(f"{row[0]} is in {row[1]}")
'''
'''
# code block
with open("students.csv") as file:
    for line in file:
        name, house = line.rstrip().split(",")
        print(f"{name} is in {house}")
'''
'''
# if we want to print the names sorted
students = []

with open("students.csv") as file:
    for line in file:
        name, house = line.rstrip().split(",")
        student = {"name": name, "house": house}
        students.append(student)

def get_name(student):
    return student["name"]

for student in sorted(students, key=lambda student: student["name"]):
    print(f"{student['name']} is in {student['house']}")
'''

# block
#from csv import reader
'''
import csv

students = []

with open("students.csv") as file:
    x = csv.reader(file)
    for row in x:
        students.append({"name": row[0], "home": row[1]})

def get_name(student):
    return student["name"]

for student in sorted(students, key=lambda student: student["name"]):
    print(f"{student['name']} is from {student['home']}")
'''
'''
import csv

students = []

with open("students.csv") as file:
    reader = csv.reader(file) # reads the csv and takes care of parsing the commas, doesn't pay attentiont to commas inside of quotes
    for name, home in reader:
        students.append({"name": name, "home": home})

for student in sorted(students, key=lambda student: student["name"]):
    print(f"{student['name']} is from {student['home']}")
'''

# block
'''
# to use DictReader
import csv

students = []

with open("students.csv") as file:
    reader = csv.DictReader(file) # requires "name,home" header in csv (first row)
    for row in reader:
        students.append({"name": row["name"], "home": row["home"]})

for student in sorted(students, key=lambda student: student["name"]):
    print(f"{student['name']} is from {student['home']}")
'''
'''
import csv

name = input("What's your name? ")
home = input("Where's your home? ")

with open("students.csv", "a") as file:
          writer = csv.writer(file)
          writer.writerow([name, home])
'''

''' # using CSV writer
import csv

name = input("What's your name? ")
home = input("Where's your home? ")

with open("students.csv", "a") as file:
          writer = csv.writer(file)
          writer.writerow([name, home])
'''

import csv

name = input("What's your name? ")
home = input("Where's your home? ")

with open("students.csv", "a") as file:
          writer = csv.DictWriter(file, fieldnames = ["name", "home"])
          writer.writerow({"name": name, "home": home})
