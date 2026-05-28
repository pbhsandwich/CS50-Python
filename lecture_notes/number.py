def main():
    x = get_int("What's x? ")
    print(f"x is {x}")

def get_int(prompt):
    while True: # adding this while loop keeps things moving
        try:
            x = int(input(prompt))
            # could also return x here to make the code simpler
        except ValueError:
            #print("x is not an integer")
            # can also use pass here:
            pass
            # pass catches the error, but doesn't do anything other than
            # keeping the loop going.
        else:
            print("exit while loop")
            break
            # could also just return x here instead of down.
            # return breaks out and returns a value.
    #print(f"x is {x}")
    return x

'''
Assume users are malicious. Assume they're trying to crash the program.
only "try" one line of code at a time. But make sure to use the else after
the except block.
'''

main()
