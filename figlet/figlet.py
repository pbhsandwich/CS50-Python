'''
FIGlet is a program that makes large letters out of ordinary characters. Sort of
a proto-ascii art thing. Supports many, many fonts.
FIGlet is ported to Python as the pyfiglet module

program goals:
expects 0 or 2 command-line arguments
    0 if user wants output text as random
    2 if user wants to output text in a specific font
        first input should be -f or --font and second should be the name of the font
prompts user for text str
outputs text in desired font

if the user provides two command-line arguments and the first is not -f or --font or the second is not the name of a font:
    program executes sys.exit

'''
import pyfiglet #import Figlet
import requests
import sys
import random
fonts = pyfiglet.FigletFont.getFonts()
if len(sys.argv) == 1:
    input = input("Input: ")
    f = pyfiglet.Figlet(font = random.choice(fonts))
    print(f.renderText(input))
elif len(sys.argv) == 2:
    #print("Invalid Usage")
    sys.exit("Invalid Usage")
elif len(sys.argv) == 3:
    if sys.argv[1] == "-f" or sys.argv[1] == "--font":
        if sys.argv[2] in fonts:
            input = input("Input: ")
            f = pyfiglet.Figlet(font = sys.argv[2])
            print(f.renderText(input))
        else:
            #print("Invalid Usage")
            sys.exit("Invalid Usage")
    else:
        #print("Invalid Usage")
        sys.exit("Invalid Usage")
else:
    #print("Invalid Usage")
    sys.exit("Invalid Usage")

'''
if len(sys.argv) == 2:
    print("Invalid Usage")
    sys.exit()
elif sys.argv[1] != "-f" or sys.argv[1] != "--font":
    if sys.argv[1] != "--font":
        print("Invalid Usage")
        sys.exit()



fonts = pyfiglet.FigletFont.getFonts()
#print(fonts)

input = input("Input: ")

if len(sys.argv) == 1:
    f = pyfiglet.Figlet(font = random.choice(fonts))
    print(f.renderText(input))
elif sys.argv[1] == "-f" or sys.argv[1] == "--font":
    if sys.argv[2] in fonts:
        f = pyfiglet.Figlet(font = sys.argv[2])
        print(f.renderText(input))
    else:
        print("Invalid Usage")
        sys.exit()
else:
    print("Invalid Usage")
    sys.exit()
'''


'''
else:
    try:
        f = pyfiglet.Figlet(font = sys.argv[2])
    except ValueError:
        print("Invalid Usage")
        sys.exit()
    else:
        if sys.argv[1] == "-f" or sys.argv[1] == "--font":
            print(f.renderText(input))
        else:
            print("Invalid Usage")
            sys.exit()
'''

'''
elif sys.argv[1] != "-f" or sys.argv[1] != "--font" or fonts.contains(input) == False:
    #if fonts.contains(input) == False:
    sys.exit
else:
    f = pyfiglet.Figlet(font = sys.argv[2])
    print(f.renderText(input))
'''
'''
elif sys.argv[1] == "-f" or sys.argv[1] == "--font":
    if input in fonts:
        f = pyfiglet.Figlet(font = sys.argv[2])
        print(f.renderText(input))

    else:
        sys.exit
else:
    sys.exit
'''

'''
#fonts = file.read().splitlines()
for i in fonts:
    f = pyfiglet.Figlet(font=slant)
    print(f.renderText('text to render'))
'''

'''
if len(sys.argv) == 0:
    f = pyfiglet.Figlet(font=slant)
    print(f.renderText('text to render'))
'''
