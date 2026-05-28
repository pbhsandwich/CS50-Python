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
