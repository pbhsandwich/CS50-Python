import inflect
p = inflect.engine()
names = [] # initialize an empty list to use for names
farewell = "Adieu, adieu, to "
while True: # loop to get list of names
    try:
        name = input("Name: ")
    except EOFError:
        print()
        if len(names) == 1:
            farewell = farewell + names[0]
            break
        elif len(names) == 2:
            farewell = farewell + names[0] + " and " + names[1]
            #farewell = farewell + names[-1]
            #print(farewell)
            break
        else:
            farewell = farewell + names[0]
            for i in range(len(names)-2):
                farewell = farewell + ", " + names[i+1]
            farewell = farewell + ", " + "and " + names[-1]
        break
    else:
        names.append(name) # update names[] with the new name

#print(farewell)

# or, equivalently, (and I think this is how they wanted me to do it)
# use p.join

joined = p.join(names)
print(f"Adieu, adieu, to {joined}")

# that was so much easier
