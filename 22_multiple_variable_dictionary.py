def average_dictionary(**keyword):
	value = list(keyword.values())
	avg = sum(value)/len(value)
	return avg
dict1 = average_dictionary(n1=1, n2= 2 , n3= 3, n4 = 4, n5 = 5)
dict2 = average_dictionary(a = 10, b = 20, c = 30, d = 40, e = 50 , f = 60, g = 70, h = 80, i = 90)

print(f"dict1 : { dict1} \n dict2 : {dict2}")



