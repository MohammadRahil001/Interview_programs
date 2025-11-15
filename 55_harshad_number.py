# harshad number : divisible by the sum of its digits

n = 156
m=n
sum = 0
prod = 1
while m!=0:
	d=m%10
	m= m//10
	sum = sum+d
if n%sum ==0:
	print("yes")
else:
	print("no")





