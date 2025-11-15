# count digits letters and spces in  string
import re
str = " hello user 101 "

digitCount = re.sub("[^0-9]","",str)
letterCount = re.sub("[^a-zA-Z]","",str)
spaceCount = re.findall("[ ]",str)
print(len(digitCount), len(letterCount), len(spaceCount))
