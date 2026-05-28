def main():
    userInput = input('Type an input')
    convert(userInput)

def convert(x):
    x = x.replace(':)', '🙂')
    x = x.replace(':(', '🙁')
    print(x)

main()
