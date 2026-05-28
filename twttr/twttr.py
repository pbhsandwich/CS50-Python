input = input("Input: ")
#print("length of input: " + str(len(input)))

for i in range(len(input)):
    if input[i] == "a" or input[i] == "A" or input[i] == "e" or input[i] == "E" or input[i] == "i" or input[i] == "I" or input[i] == "o" or input[i] == "O" or input[i] == "u" or input[i] == "U":
        #print("vowel found")
        input = input.replace(input[i], "`")
        #print(input)
    else:
        continue
#print(input)
input = input.replace("`", "")
print(input)
