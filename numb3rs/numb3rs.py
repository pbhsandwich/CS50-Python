'''
Program goal: receive an IPv4 address as an input string. Check validity of input and returns
True or False for validity.

'''

import re
import sys


def main():
    print(validate(input("IPv4 Address: ")))


def validate(ip):
    # get input, name as ip
    # if input is valid
        # return True
    # else
        # return False
    #ip = input("IPv4 Address: ") # don't need to create ip variable. This is taken care of in main().
    if matches := re.search(r"^([0-9]|[1-9][0-9]|[1-9][0-9][0-9])\.([0-9]|[1-9][0-9]|[1-9][0-9][0-9])\.([0-9]|[1-9][0-9]|[1-9][0-9][0-9])\.([0-9]|[1-9][0-9]|[1-9][0-9][0-9])$", ip):
        # return groups.
        # if each group is <= 255:
            # return True
        #else:
            #return false
        for i in range(4):
            if int(matches.group(i+1)) > 255:
                return False
            else:
                pass
        return True

    else:
        return False





if __name__ == "__main__":
    main()
