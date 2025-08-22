import re

url = 'https://www.w3schools.com/python/python_regex.asp'
url2 = 'asasdasdd https://www.google.com/ dsa'
regex = r'https?:\/\/(www\.)?[-a-zA-Z0-9@:%._\+~#=]{1,256}\.[a-zA-Z0-9()]{1,6}\b([-a-zA-Z0-9()@:%_\+.~#?&//=]*)'
result = re.search(regex, url2)

if(result != None):
    print(result.span())
    print('url found!:', result.group(0))