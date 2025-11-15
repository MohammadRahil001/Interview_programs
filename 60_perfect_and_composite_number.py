# perfect number : number equal ti sum of its factors
n =20
sum =0
for i in range(1,n-1):
	if n%i==0:
		sum=sum+i
if sum == n:
	print("yes")
else:
	print("no")
# composite number : having more factor than 1 and itself

n = 20
count = 0
for i in range(1,n+1):
	if n%i==0:count+=1
if count>2:print("yes")
else: print("no")

