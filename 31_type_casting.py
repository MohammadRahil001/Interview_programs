# type conversion : we perform math operation on same type of variables
a = 10 
print(type(a))
b = '5'
print(type(b))

# try to add a and b
try:
	sum = a+b # show an TypeError
	print(sum)
	print(type(sum))
except TypeError as e:
	print(e)

# now change tyoe of b
b = int(b)# change string into integer if possible
sum = a+b
print(sum)
# adding or concatinate string datatype 
a = str(a)
b = str(b)
sum = a+b
print(sum)
