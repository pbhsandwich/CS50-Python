import sys
import csv
from csv import reader
from tabulate import tabulate #seems redundant, but is actually very necessary

if len(sys.argv) < 2: # check if argument is too short
    sys.exit("Too few command-line arguments")
elif len(sys.argv) > 2: # check if argument is too long
    sys.exit("Too many command-line arguments")
else:
    # print(tabulate(table, headers, tablefmt="grid")) <-- this is the format for tabulate function
    order = f"{sys.argv[1]}" # save sys.argv[1] as the order to search for
    #print(f"order is {order}") # used to check
    if order[-4:] != ".csv": # check file extension
        sys.exit("Not a CSV file.")
    else:
        #print("order is a csv file")
        if order == "regular.csv" or order == "sicilian.csv": # check if order is on menu
            #print("order is on the menu")
            with open(order) as file:
                reader = csv.reader(file) # reads csv
                print(tabulate(reader, headers = "firstrow", tablefmt = "grid"))
        else:
            sys.exit("Item not on menu")
