# find factorial 
def factorial(n):
	if n<0:
		return  "no factorial for negative numbers"
	elif n == 0:
		return "factorail of 0 is 1"
	else:
		if n == 1:
			return 1
		return n* factorial(n-1)

print(factorial(4))



