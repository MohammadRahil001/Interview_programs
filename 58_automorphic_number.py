# automorphic number : which contains
#in the last digits of its square 
n =
m=n
flag =0
q = n*n 
print(q)
while m!=0:
	d=m%10;d1=q%10
	if d!=d1: flag =1
	m=m//10;q=q//10
if flag==0:
	print("no")
else:
	print("yes")


