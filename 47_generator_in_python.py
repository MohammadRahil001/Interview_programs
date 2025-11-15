# generators
def even(n):#even nuber generate function
	i = 1# set i =1 
	while n:#nth term run 
		yield 2 *i # yeild give result and sotre in it variable in generator form
		i+=1
		n-=1#decrese n by 1 every iteration
it = even(10)
print(type(it))
even_list=[]
while True:# store generstor outputs in list
	try:
		even_list.append(next(it))
	except StopIteration:
		break
print(even_list)



 