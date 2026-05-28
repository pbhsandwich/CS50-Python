# Goal: implement a program that prompts the user for a str,
# then outputs an "emojized" version of the str.

# import required modules
import emoji

# get input
input = input("Input: ")
input = input.strip()
indx = []
for i in range(len(input)):
    if input[i] == ":":
        indx.append(i)
#print(indx)

begin_indx = []
end_indx = []
for i in range(len(indx)):
    if i % 2 == 0:
        begin_indx.append(indx[i])
    else:
        end_indx.append(indx[i])

print("Begin Index: ")
print(begin_indx)
print("End Index: ")
print(end_indx)
emoji_indx = []
for i in range(len(begin_indx)):
    if "_" in input[begin_indx[i]:end_indx[i]]:
        #input = input.replace(input[begin_indx[i]:end_indx[i]], emoji.emojize(input[begin_indx[i]:end_indx[i]]))
        emoji_indx.append(emoji.emojize(input[begin_indx[i]:end_indx[i]+1], language = "alias"))
    else:
        emoji_indx.append(emoji.emojize(input[begin_indx[i]:end_indx[i]+1], language = "alias"))
print("Emoji index: ")
print(emoji_indx)

str_indx = []
'''
for i in range(len(begin_indx)):
    str_indx.append(input[begin_indx[i]:end_indx[i]+1])
    print("Begin: ")
    print(begin_indx[i])

    input = input.replace(input[begin_indx[i]:end_indx[i]+1], emoji_indx[i])
'''

for i in range(len(begin_indx)):
    #print(input[begin_indx[i]:end_indx[i]+1])
    print("Begin: ")
    print(begin_indx[i])
    print("End: ")
    print(end_indx[i])
    str_indx.append(input[begin_indx[i]:end_indx[i]+1])
    print(str_indx)
    #input = input.replace(input[begin_indx[i]:end_indx[i]], emoji_indx[i])
print("String Index: ")
print(str_indx)
#print("Update: ")
#print(input)

for i in range(len(begin_indx)):
    input = input.replace(str_indx[i], emoji_indx[i])

print(input)

# get input
# find each instance of ":", save indices to a list.
# even-numbered indices represent the beginning index of each emojize_str.
# odd-numbered indices represent the ending index of each emojize_str.
# replace each instance of paired ":" with emojized character
# print string


'''
# search input and save the string bracketed between ":" characters
for i in range(len(input)): # run through input str
    if input[i] == ":":
        end = i # save location of last ":" instance
        for j in range(len(input)-i):
            #emoji_str[j] = input[j]
            if input[j] == ":":
                begin = j # save first location of ":" instance
                break

emoji_str = str(input[begin:end+1])
print(emoji_str) # used to check that begin and end indices are correct

if "_" in emoji_str:
    print("Output: " + f"{input[0:begin]}" + emoji.emojize(emoji_str))
else:
    print("Output: " + f"{input[0:begin]}" + emoji.emojize(emoji_str, language = "alias"))

'''
