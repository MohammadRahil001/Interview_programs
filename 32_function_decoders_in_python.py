# decoders in python
'''
A decoders is a function that modify the behaviour of another function without changing it source code .
'''
 
# 1 - function decoders
def welcome(fx):
	def mfx(*t,**d):#*t -> pass tuple and **d pass dictionary as argument in functio
		print("Before hello function called...")
		fx(*t,**d)
		print("End of function mfx")
	return mfx
	
# decoder function without arguments
@welcome
def hello():
	print("hello function called")

# decoder function with arguments
@welcome
def add(a,b):
	print(a+b)
	
hello()
add(2,3)
	
	


