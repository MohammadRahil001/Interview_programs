# krishna murthy special number : number which equao to the sum of factorials of its digits
import math
n =145
m=n
sum =0
while m!=0:
	d=m%10
	sum=sum+math.factorial(d)
	m=m//10
if sum == n:
	print("yes")
else:
	print("no")



