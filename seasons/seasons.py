from datetime import date
from datetime import datetime
import re
import sys
import inflect

'''
class Date:
    def __init__(self, today, bday):
        self.today = today
        self.bday = bday
'''

'''
def get_dates():
    bday = input("Input birthday: ")
    return bday
'''

def get_bday(bday):
    if matches := re.search(r"^[0-9][0-9][0-9][0-9][-][0-9][0-9][-][0-9][0-9]$", bday):
        #print("correct date format")
        #print(matches.group(0))
        bday = matches.group(0).split("-",3)
        #print(bday)
        bday[0] = int(bday[0])
        #print(type(bday[0]))
        bday[1] = int(bday[1])
        bday[2] = int(bday[2])
        bday_date = datetime(bday[0], bday[1], bday[2])
        #return bday_date
        #print(type(bday[0]), bday[1], bday[2])
        today = datetime(2000, 1, 1)
        #today = datetime.now()
        duration = today - bday_date
        #print(duration)
        #print(duration.days)
        p = inflect.engine()
        duration_in_min = duration.days*24*60
        return(f"{p.number_to_words(duration_in_min, andword = "").capitalize()} minutes")
    else:
        sys.exit("Incorrect date format")

def main():
    bday = input("Birthday: ")
    print(get_bday(bday))


    #today = datetime.now()



if __name__ == "__main__":
    main()
