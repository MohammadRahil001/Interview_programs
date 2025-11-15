# special number : sum of digit plus product of digit equl to original number

n = 59
m=n
sum = 0
prod = 1
while m!=0:
	d= m%10
	m = m//10
	sum = sum +d
	prod = prod*d
if sum+prod==n:
	print("yes ")
else:
	print("no")
	





