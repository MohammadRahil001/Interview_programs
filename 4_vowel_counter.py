# count number of volwels in sentence.
user_input = input("Enter a string ")
lst = ['a', 'e', 'i', 'o', 'u']
count = 0
for i in user_input:
	if i in lst:
		count+=1

print("total numbers of vowels : " , count)

