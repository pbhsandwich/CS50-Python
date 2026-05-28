charge = 50

while charge > 0:
    print("Amount Due: " + str(charge))
    paid = int(input("Insert Coin: "))
    if paid == 25 or paid == 10 or paid == 5:
        charge = charge - paid
    else:
        continue

charge = abs(charge)
print("Change Owed: " + str(charge))
