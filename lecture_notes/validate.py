# BLOCK
'''
# check email in a very logical way. Not the best way to do it.
email = input("What's your email? ").strip() # get user input

# check if "@" is in email
if "@" in email and "." in email:
    print("Valid")
else:
    print("Invalid")
'''

# BLOCK
'''
email = input("What's your email? ").strip() # get user input
username, domain = email.split("@")
if username and "." in domain: # check if username exists and if "." in domain
    print("Valid")
else:
    print("Invalid")
'''

'''
# BLOCK
email = input("What's your email? ").strip() # get user input
username, domain = email.split("@")
if username and domain.endswith(".edu"): # check if username exists and if "." in domain
    print("Valid")
else:
    print("Invalid")
'''

# regular expressions are patterns. re is the library we use to define patterns and search for patterns
# re.search(pattern, string, flags=0)
# docs.python.org/3/library/re.html for documentation
'''
import re

email = input("What's your input? ").strip()

if re.search("@", email):
    print("Valid")
else:
    print("Invalid")
'''

#block
'''
import re
email = input("What's your input? ").strip()
if re.search(r".+@.+\.edu", email): # .+ and ..* are equivalent. r indicates a raw string
    print("Valid")
else:
    print("Invalid")
'''

'''
# block
import re
email = input("What's your input? ").strip()
if re.search(r"^.+@.+\.edu$", email): # .+ and ..* are equivalent. r indicates a raw string
# ^ is beginning, $ is ending
    print("Valid")
else:
    print("Invalid")
'''

'''
# block
import re
email = input("What's your input? ").strip()
if re.search(r"^[^@]+@[^@]+\.edu$", email): # .+ and ..* are equivalent. r indicates a raw string
# ^ is beginning, $ is ending
# [^@] = anything BUT "@"
    print("Valid")
else:
    print("Invalid")
'''
'''
import re
email = input("What's your input? ").strip()
if re.search(r"^[a-zA-Z0-9_]+@[a-zA-Z0-9_]+\.edu$", email):
    # .+ and ..* are equivalent. r indicates a raw string
    # ^ is beginning, $ is ending
    # [^@] = anything BUT "@"
    print("Valid")
else:
    print("Invalid")
'''
# block
'''
import re
email = input("What's your input? ").strip()
if re.search(r"^\w+@\w+\.edu$", email):
    # .+ and ..* are equivalent. r indicates a raw string
    # ^ is beginning, $ is ending
    # [^@] = anything BUT "@"
    # can use (A|B|C) to say "A or B or C"
    print("Valid")
else:
    print("Invalid")
'''

'''
import re
email = input("What's your input? ").strip()
if re.search(r"^\w+@\w+\.edu$", email, re.IGNORECASE):
    # .+ and ..* are equivalent. r indicates a raw string
    # ^ is beginning, $ is ending
    # [^@] = anything BUT "@"
    # can use (A|B|C) to say "A or B or C"
    print("Valid")
else:
    print("Invalid")
'''

'''
import re
email = input("What's your input? ").strip()
if re.search(r"^\w+@(\w+\.)?\w+\.edu$", email, re.IGNORECASE):
    # .+ and ..* are equivalent. r indicates a raw string
    # ^ is beginning, $ is ending
    # [^@] = anything BUT "@"
    # can use (A|B|C) to say "A or B or C"
    print("Valid")
else:
    print("Invalid")
'''

# re.match(pattern, string, flags=0) matches beginning of string (doesn't need ^ at beginning)
# re.fullmatch(pattern, string, flags=0) matches beginning and end of string (doesn't need ^ at beginning or $ at end)

