list = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
]
'''
month = "month"
print(month)
print(month[1])
'''

while True:
    date = input("Date: ")
    date = date.strip()
    if date[0].isnumeric() == True:
        try:
            month, day, year = date.split("/")
        except ValueError:
            print()
            pass
        else:
            if int(month) < 13 and int(day) < 31:
                break
            else:
                # prompt again
                pass

    elif date[0].isalpha() == True:
        try:
            month, day, year = date.split(" ")
        except ValueError:
            pass
        else:
            month = month.capitalize()
            month = list.index(month) + 1
            if day[len(day)-1] == ",":
                day = day.replace(",", "")
                if int(month) < 13 and int(day) < 31:
                    break
                else:
                        # prompt again
                    pass
            else:
                pass

month = int(month)
day = int(day)
print(f"{year}-{month:02}-{day:02}")
# not my cleanest work, but it will do.
