# iterators in python
l1 = [20,30,40,50,60,70,80]
it = iter(l1)
while True:
	try:
		print(next(it))# give list item and point to next item.
	except StopIteration:
		break
