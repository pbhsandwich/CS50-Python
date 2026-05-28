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
