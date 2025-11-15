def prime_no(n):
	for i in range(2,n):
		if n%i==0:
			return False
	return True
n = 4
prime_no(n)	
		
if prime_no(n):
	print(f"{n} is a prime number.")
else:
	print(" non prime number")

	
	
	
	