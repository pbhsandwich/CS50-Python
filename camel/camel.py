name = input("Type a name in camel case: ")
#name.replace("A", "aaa")
#print(name)


for i in range(len(name)):
    #print(i)
    if name[i].isupper() == True:
        #print("Uppercase found.")
        name = name.replace(name[i], "_" + name[i].lower())

print(name)


