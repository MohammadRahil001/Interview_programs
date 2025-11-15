# count charector in string
user_input = input("Enter a string ")
char = input("Which charector count")
count = 0
for i in user_input:
	if i == char:
		count += 1
print(f"{char} occured in {user_input} {count} times ")



