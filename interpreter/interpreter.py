# ask for input
input = input("Type a mathematical expression: ")

# remove end and beginning whitespace
input = input.strip()

# assign appropriate x,y,z values according to input
x,y,z = input.split(" ")
x = int(x)
z = int(z)

if y == "+":
    value = float(x + z)
elif y == "-":
    value = float(x - z)
elif y == "*":
    value = float(x * z)
else:
    value = float(x / z)

print(value)
