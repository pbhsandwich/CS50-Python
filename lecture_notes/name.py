import sys

# block
'''
try:
    print("hello, my name is", sys.argv[1])
except IndexError:
    print("Too few arguments.")
    pass
'''
'''
what is sys.argv[0]? sys.argv[0] is the name of the file that you're executing
or interpreting. change the 1 to a 0 and see what happens.
'''

# block
'''
if len(sys.argv) < 2:
    print("Too few arguments")
elif len(sys.argv) > 2:
    print("Too many arguments")
else:
    print("Hello, my name is", sys.argv[1])
'''

# block
'''
if len(sys.argv) < 2:
    #print("Too few arguments")
    sys.exit("Too few arguments")
elif len(sys.argv) > 2:
    #print("Too many arguments")
    sys.exit("Too many arguments")

print("Hello, my name is", sys.argv[1])
'''

# block
if len(sys.argv) < 2:
    sys.exit("Too few arguments")

for arg in sys.argv[1:]:
    print("Hello, my name is", arg)
