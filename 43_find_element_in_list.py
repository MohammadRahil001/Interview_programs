l1 = [1,2,'A','hello','@',5,'10',3+2j]
print(l1)

l2=[]
for i in l1:
	if type(i) == int:
		l2.append(i)

print(l2)
