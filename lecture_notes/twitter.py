# get url of twitter page to extract username
'''
url = input("URL: ").strip()
#print(url)

username = url.replace("https://twitter.com/", "")
print(f"Username: {username}")
'''

'''
url = input("URL: ").strip()
#print(url)

username = url.replace("https://twitter.com/", "")
print(f"Username: {username}")
'''

'''
url = input("URL: ").strip()
#print(url)

username = url.removeprefix("https://twitter.com/")
print(f"Username: {username}")
'''


'''
# re.sub method
# re.sub(pattern, repl, string, count=0, flags=0)
import re
url = input("URL: ").strip()
#print(url)

username = re.sub(r"https://twitter.com/", "", url)
print(f"username: {username}")
'''

'''
import re
url = input("URL: ").strip()
#print(url)

username = re.sub(r"^(https?://)?(www\.)?twitter\.com/", "", url)
print(f"username: {username}")
'''

'''
import re
url = input("URL: ").strip()
matches = re.search(r"^https?://(www\.)?twitter\.com/(.+)$", url, re.IGNORECASE)
if matches:
    print(f"Username:", matches.group(2))
'''

'''
import re
url = input("URL: ").strip()
#matches = re.search(r"^https?://(www\.)?twitter\.com/(.+)$", url, re.IGNORECASE)
if matches := re.search(r"^https?://(?:www\.)?twitter\.com/(.+)$", url, re.IGNORECASE):
    print(f"Username:", matches.group(1))
'''

'''
import re
url = input("URL: ").strip()
#matches = re.search(r"^https?://(www\.)?twitter\.com/(.+)$", url, re.IGNORECASE)
if matches := re.search(r"^https?://(?:www\.)?twitter\.com/([a-z0-9_]+)", url, re.IGNORECASE):
    print(f"Username:", matches.group(1))
'''
