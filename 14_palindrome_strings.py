# palindrome string
str1 = "Love"
str2 = "lool"
def palindrome(str):
	if str == str[::-1]:
		print(f"yes {str} is palindrome.")
	else:
		print("not palindrome")

palindrome(str1)
palindrome(str2)