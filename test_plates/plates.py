# this initial code commented below is the original code
'''
def main():
    plate = input("Plate: ")
    if is_valid2(plate) == True:
        print("Valid")
    else:
        print("Invalid")


def is_valid2(s):
    if len(s) <= 6 and len(s) >= 2 and s.isalnum() == True and s[0:2].isalpha() == True:
        # if first num == 0, return False
        # else
            # if isnumeric()
                # return True
            # else
                # return False
        if s.isalpha() == True:
            return True
        else:
            for i in range(len(s)):
                if s[i].isnumeric() == True:
                    if s[i:len(s)].isnumeric() == True:
                        if s[i] != '0':
                            return True
                        else:
                            return False
                    else:
                        return False
    else:
        return False

main()
'''
# code to use pytest on the original plates.py code
def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")

def is_valid(s):
    if len(s) <= 6 and len(s) >= 2 and s.isalnum() == True and s[0:2].isalpha() == True:
        if s.isalpha() == True:
            return True
        else:
            for i in range(len(s)):
                if s[i].isnumeric() == True:
                    if s[i:len(s)].isnumeric() == True:
                        if s[i] != '0':
                            return True
                        else:
                            return False
                    else:
                        return False
    else:
        return False


if __name__ == "__main__":
    main()







'''
check that first two characters are letters DONE

length must be between 2 and 6 characters DONE

numbers must come at the end. Letters can't come after numbers.

first number cannot be 0 check using isnumeric() and first number != 0

no punctuation marks DONE

As an interesting sidenote, the last time I submitted this code I needed 3 different
functions and around 70 lines of code. This time around I did it in 32. So I think
I'm getting better at this stuff.
'''
