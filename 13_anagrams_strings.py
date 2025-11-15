# compare 2 string anagrams
str1 = "Listen"
str2 = "Silent"
# make in same case
str1 = str1.lower()
str2 = str2.lower()
if sorted(str1) == sorted(str2):
	print(f"{str1} and {str2} are anagrams")
else:
	print("not anagrams")
