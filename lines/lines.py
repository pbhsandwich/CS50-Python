import sys

comLocal = []
comBegin = []
comEnd = []

if len(sys.argv) < 2:
    sys.exit("Too few command-line arguments")
elif len(sys.argv) > 2:
    sys.exit("Too many command-line arguments")
else:
    #print("correct length")
    # if filename ends in ".py" (how can i check this? negative indexing)
    filename = sys.argv[1] # saving the second argument of sys.argv
    #print(filename[-3:]) # checking how negative indexing works
    if filename[-3:] == ".py":
        #print("filename is a python file") #used for testing
        # if file exists:
        try:
            readFile = open(filename, "r")
        except FileNotFoundError:
            sys.exit("File does not exist")
        else:
            fileList = readFile.readlines()
            #print(fileList[0:len(fileList)]) # that spews out a lot of nonsense
            for i in range(len(fileList)):
                fileList[i] = fileList[i].strip()
                if fileList[i].startswith("#"):
                    fileList[i] = ""
                if fileList[i].startswith("'''"):
                    comLocal.append(i)
            for i in range(len(comLocal)):
                if i % 2 == 0 or i == 0:
                    comBegin.append(comLocal[i])
                else:
                    comEnd.append(comLocal[i])

            #print(comBegin, comEnd)
            for i in range(len(comBegin)):
                # replace lines between comBegin[i] and comEnd[i] with ""
                for j in range(comBegin[i], comEnd[i]+1):
                    fileList[j] = ""

            # print fileList to check that editing was done correctly
            #for i in range(len(fileList)):
                #print(fileList[i])

            #fileList2 = [x for x in fileList if x != "" or x != "'''"]
            #for i in range(len(fileList)):
                #print(fileList2[i])

            counter = 0
            for i in range(len(fileList)):
                if len(fileList[i]) == 0:
                    #print("space or comment found")
                    #counter = counter + 1
                    pass
                else:
                    counter = counter + 1




            print(counter)

    else:
        sys.exit("Not a python file")
