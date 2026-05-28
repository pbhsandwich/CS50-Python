dict = {
    "Baja Taco": 4.25,
    "Burrito": 7.50,
    "Bowl": 8.50,
    "Nachos": 11.00,
    "Quesadilla": 8.50,
    "Super Burrito": 8.50,
    "Super Quesadilla": 9.50,
    "Taco": 3.00,
    "Tortilla Salad": 8.00
}
total = 0
total = float(total)

while True:
    #item = input("Item: ")
    try:
        item = input("Item: ").title()
    except EOFError:
        print()
        break
    except ValueError:
        pass
    except KeyError:
        pass

    else:
        try:
            total = total + float(dict[item])
        except ValueError:
            break
        except EOFError:
            print()
            break
        except KeyError:
            pass
        else:
            #round(total, 2)
            print(f"Total: ${total:.2f}")

# While true:
#   input an orde/
#   Display total price up to that point
#   if user inputs Ctrl-d
#       break and end program
# USE NUTRITION PROGRAM AS TEMPLATE FOR HOW TO USE DICT
