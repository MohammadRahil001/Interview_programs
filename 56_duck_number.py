# duck number : zeros present in it 
n = 15600
m=n
count = 0
while m!=0:
	d=m%10
	m=m//10
	if d ==0 : count+=1
if count >0:
	print("yes",count)
else:
	print("no")
	


