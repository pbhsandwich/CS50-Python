'''

name = input("What's your name? ").strip()

if "," in name:
    last, first = name.split(", ")
    name = f"{first} {last}"

print(f"hello, {name}")
'''

'''
import re
name = input("What's your name? ").strip()
matches = re.search(r"^(.+), (.+)$", name)

if matches:
    last, first = matches.groups()
    name = f"{first} {last}"

print(f"hello, {name}")
'''
'''
import re
name = input("What's your name? ").strip()
matches = re.search(r"^(.+), ?(.+)$", name)

if matches:
    #last = matches.group(1)
    #first = matches.group(2)
    #last, first = matches.groups()
    #name = f"{first} {last}"
    name = matches.group(2) + " " + matches.group(1) # 1-indexed


print(f"hello, {name}")
'''


import re
name = input("What's your name? ").strip()
#matches = re.search(r"^(.+), ?(.+)$", name)

if matches := re.search(r"^(.+), ?(.+)$", name): # := is the walrus operator. allows us to combine if with re.search
    #last = matches.group(1)
    #first = matches.group(2)
    #last, first = matches.groups()
    #name = f"{first} {last}"
    name = matches.group(2) + " " + matches.group(1) # 1-indexed for groups


print(f"hello, {name}")
