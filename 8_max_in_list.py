# maximum term in list
lst = [1, 2, 3, 4, 5, 6, 7, 8, 9]
max = lst[0]
for i in lst:
	if max < i:
		max = i
print("max term : ",max)