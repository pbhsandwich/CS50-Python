import random
'''
while True:
    number = input("Level: ")
    #number = int(number)

    if int(number) < 1:
        pass
    else:
        if number.isalpha() == True:
            pass
        else:
            break
'''
while True:
    number = input("Level: ")
    try:
        num_check = int(number)
    except ValueError:
        pass
    else:
        if num_check > 1:
            break
        else:
            pass

print("Integer greater than 0 obtained")

solution = random.randint(1,int(number))
print(f"Solution is {solution}")

while True:
    guess = input("Guess the number: ")
    if guess.isalpha() == True:
        pass
    else:
        guess = int(guess)
        if guess == solution:
            print("Just right!")
            break
        elif guess < solution:
            print("Too small!")
            pass
        else:
            print("Too large!")


