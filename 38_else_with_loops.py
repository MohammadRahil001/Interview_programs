# using else with loops
i = 1
while i<=10:
	print(i, end=" ")
	if i ==5:
		break
	i = i +1
else:
	print("else statement executing")
	
print(" ")

j=0
while j <=10:
	print(j,end=" ")
	if j == 12:
		break
	j+=1
else:
	print("you ate in else ")


for k in range(10):
	print(k,end = " ")
	if k == 12:
		break
else:
	print("else with for loop")


