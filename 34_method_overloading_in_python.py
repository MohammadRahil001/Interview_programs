# function overloading

# method 1 : using default arguments
def greet(name,greeting="hello"):
	return f"{greeting}, {name}"
print(greet("Rahil"))# give a argument
print(greet("bhai"))# pass another argument to same function


# method 2 : using variable-length arguments
def add(*t):# *t use as passing a tuple to function add like (1,2,3....)
	return sum(t)
print(add(1,2)) # pass 2 arguments to same function
print(add(2,3,4)) # pass 3 arguments
print(add(5,6,7, 8, 9)) # you can pass so many such as 

# method 3 : using functool.singledispatch
from functools import singledispatch

@singledispatch # create a decorator of class singledispatch from functoos module
def process(value):# define a function with value and it is now object of class singledispatch
	raise NotImplementedError("unsupported type")
@process.register(int)#another decorator of process function 
def _(value):
	return f"processing an integer : {value}"
	
@process.register(str)
def _(value):
	return f"processing with string {value}"

print(process(10))
print(process("string"))


#method 4 : using class method
'''
this code not work because python not support method oveloading like java or c++
class math:
	@staticmethod
	def multiply(a,b):
		return a*b
		
	@staticmethod
	def multiply(a,b,c):
		return a*b*c
		
'''

#this method work
class math:
	@staticmethod #@staticmethod make function multiply static from instance function it does not need self and multiply logiclly belong to math class but no need to touch object data
	def multiply(*t):#use tuple as parameter 
		result = 1
		for i in t:
			result*=i
		return result
m1 = math() # class object created 
print(m1.multiply(2,3))# pass 2 argumnets
print(m1.multiply(2,3,4))# pass 3 arguments



