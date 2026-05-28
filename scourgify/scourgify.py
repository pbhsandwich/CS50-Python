import sys
import csv
#from csv import reader
after = []
students =[]
names = []
first = []
last = []
house = []

if len(sys.argv) < 3:
    sys.exit("Too few command-line arguments")
elif len(sys.argv) > 3:
    sys.exit("Too many command-line arguments")
else:
    print("Correct number of command-line arguments")
    with open(sys.argv[1]) as file:
        source = csv.DictReader(file)
        #for name, house in source:
            #students.append({"name": name, "house": house})
        for row in source:
            students.append({"name": row["name"], "house": row["house"]})
        for student in students:
            #print(f"{student['name']} is in {student['house']}")
            names.append(student["name"]) # save keys as names in "_____, _____" format
            house.append(student["house"]) # save values as house names
        for i in range(len(names)):
            #print(names[i])
            #first.append(), last.append() = names[i].split(",")
            x, y = names[i].split(",") # split names
            last.append(x) # save first entry as the last name
            first.append(y) # save second entry as first name
        for i in range(len(first)):
            first[i]=first[i].strip()
            last[i]=last[i].strip()
        with open(sys.argv[2], "w") as file:
            writer = csv.DictWriter(file, fieldnames = ["first", "last", "house"])
            writer.writeheader()
            for i in range(len(first)):
                writer.writerow({"first": first[i], "last": last[i], "house": house[i]})
