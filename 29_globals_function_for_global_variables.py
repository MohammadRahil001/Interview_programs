x = 10 # global variable
y= 10 # global variable
def func1():
	x = 20 # local variable
	d = globals()# return dictionary of all globals variables
	d['y']= 30 # change global variables using globals dictionary d
	print("local x = %d  global x = %d global y = %d"%(x,d['x'],d['y']))
func1()



