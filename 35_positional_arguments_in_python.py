# positional arguments
def f1(a,b):
	print("a = ", a," b = ", b)

f1(1,2)# positional arguments
#f1(a=1 , b) syntax error 
# f1(1,a=2) give syntax error
f1(1,b=2)
# f1(b=1,2) also give syntax error
f1(a=3,b=4) # keyword argument
