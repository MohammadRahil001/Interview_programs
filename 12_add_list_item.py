#add two list
lst1 = [1,2,3]
lst2 = [4,5,6]
lst = lst1 +lst2
print(lst)

# adding element together
lst =[]
for i in range(0,len(lst1)):
	lst.append(lst1[i]+lst2[i])
	
print(lst)