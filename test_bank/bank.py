'''
# ask user for greeting
answer = input("Type a greeting. ")

# ignore leading whitespace and eliminate case sensitivity
answer = answer.lower().strip()


if answer.startswith("hello"):
    print("$0")
elif answer.startswith("h"):
    print("$20")
else:
    print("$100")
'''

def main():
    # ask user for greeting
    answer = input("Type a greeting. ")

    # ignore leading whitespace and eliminate case sensitivity
    #answer = answer.lower().strip()
    amount = value(answer)
    print(amount)

def value(greeting):
    answer = answer.lower().strip()
    if greeting.startswith("hello"):
        return(int("0"))
    elif greeting.startswith("h"):
        return(int("20"))
    else:
        return(int("100"))


if __name__ == "__main__":
    main()
