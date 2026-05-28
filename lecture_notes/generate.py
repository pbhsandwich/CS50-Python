#import random
import statistics

# block
'''
cointoss = choice(["heads", "tails"]) # square brackets indicate a list
print(cointoss)
'''

# block
'''
cointoss = random.randint(1,10)
print(cointoss)
'''

# block
'''
cards = ["jack", "queen", "king"]
random.shuffle(cards)
for card in cards:
    print(card)
'''

# block

average = statistics.mean([1,2,3,4,5,6,7,8,9,10])
print(average)
