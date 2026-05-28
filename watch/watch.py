# imports
import re
import sys

def main():
    print(parse(input("HTML: ")))

def parse(s):
    if matches := re.search(r'.+src=".+(youtube\.com).+/(.+)".+', s):

        identifier = matches.group(2)
        #print(identifier)
        #if matches.group(1) == "www.youtube.com" or matches.group(1) == "youtube.com":
        #print("link is on youtube")
        link = f"https://youtu.be/{identifier}"
        return(link)
        #else:
            #print("not youtube")
            #return(None)
    else:
        return(None)


if __name__ == "__main__":
    main()
# it's really not that deep
