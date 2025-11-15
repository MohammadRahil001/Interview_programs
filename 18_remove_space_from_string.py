# removing whitespace from string
# method 1
import re
str = "Py t ho n"
space = re.compile(r'\s+')
result = re.sub(space,"",str)
print(result)

#method 2
str = "Py th o n"
str1 = "".join(char for char in str if char != " ")
print(str1)

# method 3
str = "Py t hon"
str1 = str.replace(" ","")
print(str1)

