'''
def main():
    f = get_fraction()
    #x, y, = f.split('/')
    #percent = int(x)/int(y)*100
    if f >= 99 and f <= 100:
        print("F")
    elif f >= 0 and f <= 1:
        print("E")
    elif f > 1 and f < 99:
        f = round(f)
        print(f"{f}%")

def get_fraction():
    while True:
        fraction = input("Fraction: ")
        try:
            x, y, = fraction.split('/')
        except ValueError:
            pass
        else:

            try:
                percent = (100*int(x))/int(y)
            except ValueError:
                pass
            except ZeroDivisionError:
                pass
            #except percent > 100:
                #pass

            else:
                if percent > 100:
                    pass
                else:
                    return percent

main()
'''
'''
def main():
    fraction = input("Fraction: ")
    percentage = convert(fraction)
    if str(percentage).isnumeric() == True:
        print(gauge(percentage))

def convert(fraction):
    # expects X/Y as input, returns fraction as percentage rounded
    # to nearest int between 0 and 100 inclusive. if X and Y are not integers
    # then raise a ValueError. if Y is 0, then raise ZeroDivisionError
    try:
        x, y, = fraction.split('/')
    except ValueError:
        pass
    else:

        try:
            percentage = (100*int(x))/int(y)
        except ValueError:
            pass
        except ZeroDivisionError:
            pass
            #except percent > 100:
                #pass

        else:
            if percentage > 100:
                pass
            else:
                return percentage

def gauge(percentage):
    # expects int as input and returns str.
    # E if int is less than or equal to 1.
    # F if int is greather than or equal to 99
    # else "Z%", where Z is percentage
    if percentage <= 1:
        return("E")
    elif percentage >= 99:
        return("F")
    else:
        return(f"{percentage}%")

if __name__ == "__main__":
    main()
'''

def main():
    fraction = input("Fraction: ")
    percentage = convert(fraction)
    #print(percentage)
    print(gauge(percentage))


def convert(fraction):
    # expects str in X/Y format, X and Y integers
    x, y = fraction.split("/")
    if x.isnumeric() == False or y.isnumeric() == False:
        #exit()
        raise ValueError("Non-numeric input")

    if int(y) == 0:
        raise ZeroDivisionError("Division by 0")
    if int(x) > int(y):
        raise ValueError("Error")
    else:
        try:
            percentage = round(100*int(x)/int(y))
            #print(percentage)
        except ValueError:
            raise ValueError("x or y not an integer.")
        except ZeroDivisionError:
            raise ZeroDivisionError("Division by 0 not allowed.")
        else:
            return(percentage)
    # returns fraction as percentage rounded to nearest int between 0 and 11, incl
    # if X and/or Y is not int --> ValueError
    # if X > Y --> ValueError
    # if Y == 0 --> ZeroDivisionError


def gauge(percentage):
    if percentage <= 1:
        return("E")
    elif percentage >= 99:
        return("F")
    else:
        return(f"{percentage}%")

if __name__ == "__main__":
    main()
