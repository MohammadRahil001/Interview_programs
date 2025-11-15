# prime number
n = 2274
flag=1
for i in range(2,n):
	if n%i==0:flag=0

if flag==0:
	print("no")
else:
	print("yes")

