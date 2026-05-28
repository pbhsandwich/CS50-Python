# PSEUDOCODE
# food item input
# food item saved to dictionary
# quantity value increased by one
# sort dictionary alphabetically
# print dictionary

d = {} # initializes an empty dictionary

while True: # loop to get inputs

    try: #try getting an item
        item = input()
    except EOFError: # except when user inputs Ctrl-d
        print()
        break
    else:
        # add if statement to check if item is already in.
        # if item is in dict, increment quantity by 1.
        # else: reset quantity to 1.
        item = item.upper() # make input uppercase
        quantity = 1 # initialize a quantity
        if item in d: # increment quantity
            quantity = quantity + 1
        else: # leave quantity = 1
            pass
        d.update({item: quantity}) # update dictionary
        
# sort dictionary keys alphabetically
d = dict(sorted(d.items()))

# print quantities of items along with their items
for item in d:
    print(d[item], item)
