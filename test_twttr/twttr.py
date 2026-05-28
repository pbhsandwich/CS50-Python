'''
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
'''
def main():
    # get input
    word = input("Input: ")

    # use shorten function
    output = shorten(word)
    # print result
    print(f"str is {output}")


def shorten(word):
    print("Shortening word...")
    # shorten input by eliminating
    for i in range(len(word)):
        #print(i)
        if word[i] == "a" or word[i] == "A" or word[i] == "e" or word[i] == "E" or word[i] == "i" or word[i] == "I" or word[i] == "o" or word[i] == "O" or word[i] == "u" or word[i] == "U":
            #print("vowel found")
            word = word.replace(word[i], "`", 1)
            #word[i] = replace()"`"
            #print(word)
            continue
        else:
            #print("vowel not found")
            continue
    output = word.replace("`", "")
    return(output)
#print(input)
#input = input.replace("`", "")


if __name__ == "__main__":
    main()

