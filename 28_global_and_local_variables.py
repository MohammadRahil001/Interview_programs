# global and local variable
x = 10 # global variable
def function1():
	x = 20 # local variable
	print(f"x from local space x = {x}")


print(f"x from global space x = {x}")
function1()
def function2():
	global x
	x = 30 # global x is uodate 10 to 30
	print(f"update global x from local space x global = {x}")
function2()
