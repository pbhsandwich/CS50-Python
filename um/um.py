import re
import sys

def main():
    print(count(input("Text: ")))


def count(s):
    if matches := re.findall(r"\b(um)\b", s, re.IGNORECASE):
        return(len(matches))
    else:
        return(0)

if __name__ == "__main__":
    main()


'''
Implementation notes:
https://www.youtube.com/watch?v=Z66TeSTcP-Q this is a good video on back references. NOTE: this
Use boundary /b(um)/b to capture specifically um as a word

'''
