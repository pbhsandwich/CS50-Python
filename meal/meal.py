def main():
    time = input("What time is it? ")
    t = convert(time)

    # if statement for returning correct response
    if t >= 7 and t <= 8:
        print("breakfast time")
    elif t >= 12 and t <= 13:
        print("lunch time")
    elif t >= 18 and t <= 19:
        print("dinner time")

def convert(x):
# Function purpose: Convert time variable (str) in 24-hour format to a float
    hours, minutes = x.split(":")
    hours = float(hours)
    minutes = float(minutes)
    minutes = minutes/60
    t = hours + minutes
    return t

# This structure allows check50 to test the convert function separately from the main function,
# so it's important to keep this in.
if __name__ == "__main__":
    main()
