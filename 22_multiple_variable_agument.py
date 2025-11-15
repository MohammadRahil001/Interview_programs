#variable length argument in python
def average(*t):#*t use to pass multiple agrument
	avg = sum(t)/len(t)
	return avg
avg1 = average(1,2,3,5,5)
avg2 = average(9,8,7,6,5,4,3,2,1,0)
print(f"avg1 : {avg1} \n avg2 : {avg2}")








