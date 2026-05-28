import random

def main():
    level = get_level()
    #print(f"Level is {level}")
    x = []
    y = []

    for i in range(10):
        xi = generate_integer(level)
        x.append(xi)
        # print(x)
        yi = generate_integer(level)
        y.append(yi)
    #print(x)
    #print(y)
    wins = 0
    for i in range(10):
        count = 0
        while True:
            if count < 3:
                answer = int(input(f"{x[i]} + {y[i]} = "))
                if answer == (x[i] + y[i]):
                    wins = wins + 1
                    break
                else:
                    print("EEE")
                    count = count + 1
                    pass
            else:
                print(x[i] + y[i])
                break

        print(f"Score: {wins}")





def get_level():
    while True:
        try:
            x = int(input("Level: "))
        except ValueError:
            pass
        else:
            if x == 1 or x == 2 or x == 3:
                return(x)
            else:
                pass

def generate_integer(level):
    if level == 1:
        start = 0
    else:
        start = 10**(level-1)
    end = (10**level) - 1
    y = random.randint(start,end)
    return y


if __name__ == "__main__":
    main()
