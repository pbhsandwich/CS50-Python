'''
Program Description:
Prompt a user for an email address via input, then print "Valid" or "Invalid" based on
if the email is syntactically correct. Do NOT use re methods for checking the regex.
Instead, use validator-collection or validators from PyPI. Do not validate the existence of the email address's domain name.
'''

from validator_collection import validators
from validator_collection import checkers

def main():
    print(validate(input("Email: ")))

def validate(s):
    if checkers.is_email(s) == True:
        return("Valid")
    else:
        return("Invalid")

if __name__ == "__main__":
    main()

