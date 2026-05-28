import re
import sys


def main():
    print(convert(input("Hours: ")))


def convert(s):
    if matches := re.search(r"^([1-9][0-9]?:?[0-9]?[0-9]?) (AM|PM) to ([1-9][0-9]?:?[0-9]?[0-9]?) (AM|PM)$", s): # check if formatting is roughly correct
        #print(matches.group(1), matches.group(2), matches.group(3), matches.group(4))

        # [0-9:]+ this one works for mostly everything except for leading zeros

        # separate input values into hours, minutes, and AM/PM designation
        if ":" in matches.group(1):
            startHours, startMinutes = matches.group(1).split(":")
            #if startHours.startswith("0") or (len(startMinutes) > 2 and startMinutes[0] == "0"):
                #raise ValueError
            startHours = int(startHours)
            startMinutes = int(startMinutes)
            #print(startHours, startMinutes)
        else:
            startHours = matches.group(1)
            startMinutes = 0
            startHours = int(startHours)
            startMinutes = int(startMinutes)
            #print(startHours, startMinutes)

        if ":" in matches.group(3):
            endHours, endMinutes = matches.group(3).split(":")
            endHours = int(endHours)
            endMinutes = int(endMinutes)
            #print(endHours, endMinutes)
        else:
            endHours = matches.group(3)
            endMinutes = 0
            endHours = int(endHours)
            endMinutes = int(endMinutes)
            #print(endHours, endMinutes)

        if matches.group(2) == "AM":
            if startHours > 12:
                raise ValueError
            else:
                pass

        if matches.group(4) == "AM":
            if endHours > 12:
                raise ValueError
            else:
                pass

        if startMinutes >= 60 or endMinutes >= 60:
            raise ValueError

        if matches.group(2) == "PM" and startHours != 12:
            startHours = startHours + 12

        if matches.group(4) == "PM" and endHours != 12:
            endHours = endHours + 12

        if matches.group(2) == "AM" and startHours == 12:
            startHours = 0

        if matches.group(4) == "AM" and endHours == 12:
            endHours = 0

        #if startMinutes.startswith(0) or startHours.startswith(0) or


        return(f"{startHours:02}:{startMinutes:02} to {endHours:02}:{endMinutes:02}")



        # if 3 has : --> split into 2 parts
        # if am --> keep values
        # if pm --> add 12 to hours
        # if time has :
            # if second number > 60
                # raise ValueError
        # if AM and hours > 12 --> raise ValueError
        #pass
    else:
        raise ValueError





if __name__ == "__main__":
    main()


'''
Program notes:
returning None type after printing matches.group(_). Why is this?
UPDATE: the None return is because convert() was not returning a value, so main() was
not able to print a return value.



'''
