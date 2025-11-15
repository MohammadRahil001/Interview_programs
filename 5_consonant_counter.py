#consonant counter in a string
user_input = input("Enter a string ")
lst = ['a', 'e', 'i', 'o','u']
num = ['1','2','3','4','5','6','7','8','9','0']
count = 0
for i in user_input:
	if i not in lst and i not in num:
		count+=1

print("Total Consonant : ", count)
