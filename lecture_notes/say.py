import cowsay
import sys

'''
if len(sys.argv) == 2:
    cowsay.trex("hello, " + sys.argv[1])
'''

from sayings import hello # import the hello function from sayings.py. this will
# find the module, read it, then return the desired function. So it will call anything
# that's in the parent file.

if len(sys.argv) == 2:
    hello(sys.argv[1])

