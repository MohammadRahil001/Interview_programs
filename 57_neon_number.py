# neon number : number , digit of whose square are equal to the number itself

n = 9
m = n**2
sum =0
while m !=0:
	d=m%10
	sum=sum+d
	m=m//10
if sum ==n:
	print("yes")
else:
	print("no")



