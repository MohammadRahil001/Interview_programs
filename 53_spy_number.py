# spy number 

n = 132
m=n
sum=0
prod=1
while m!=0:
	d=m%10
	print(d)
	m=m//10
	print(m)
	sum =sum+d
	print(sum)
	prod=prod*d
	print(prod)
if sum == prod:
	print("yes")
else:
	print("no")




