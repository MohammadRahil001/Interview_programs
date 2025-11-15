# palindrome number 
#1001 --> 1001 palindrome
# 2001 --1002 not palindrome


n = 20002
m = n
sum = 0
while m!=0:
	# logic 
	d = m%10
	print(d)
	sum = sum * 10+d
	print(sum)
	m = m//10
	print(m)
# check number is palindrome or not
if sum == n:
	print("yes")
else:
	print("no")





