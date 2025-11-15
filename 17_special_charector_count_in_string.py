# find special charector 
str = "hello @ special ch@rector !!"
special_char = "%|=[]<>{}@#₹_&-+()*':;!?/~`|•$^"
count = 0
for i in str:
	if i in special_char:
		count += 1
print(count)


