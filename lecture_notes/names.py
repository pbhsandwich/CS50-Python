# block
'''
names = [] # initializes an empty list

for _ in range(3): # use underscore when the iterating number isn't used
    names.append(input("What's your name? "))

for name in sorted(names): # sorted defaults to alphabetical
    print(f"hello, {name}")
'''

#name = input("what's your name? ")


#file = open("names.txt", "a") # the "w" tells open that the user will write in it as well

#file.close() # not pythonic, but closes the file

'''
name = input("What's your name? ")

file = open("names.txt", "w")
file.write(name)
file.close()

'''

'''
# automates closing the file
with open("names.txt", "a") as file:
    file.write(f"{name}\n")
# after this runs, the file closes automatically.
'''

'''
with open("names.txt", "r") as file: # r is for read
    lines = file.readlines() # reads all of the lines, storing them in a variable called lines

for line in lines:
    print("hello,", line.rstrip()) # print gives an automatic new line at the end of each
'''

'''
with open("names.txt", "r") as file:
    for line in file: #iterates over every line in the file
        print("hello,", line.rstrip()) # rstrip removes the new line at the end
'''
'''

# if we want to print the sorted list
names = []

with open("names.txt") as file: # no "r" defaults to reading
    for line in file:
        names.append(line.rstrip())

for name in sorted(names):
    print(f"hello, {name}")

'''
'''
# more compactly:
with open("names.txt") as file:
    for line in sorted(file): # sorts the actual file, not just reading stuff off and sorting a new list
        print("hello,", line.rstrip())
'''

names = []

with open("names.txt") as file: # no "r" defaults to reading
    for line in file:
        names.append(line.rstrip())

for name in sorted(names):
    print(f"hello, {name}")

    
