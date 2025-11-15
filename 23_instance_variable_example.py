class test:
	def __init__(self):
		# 1 instance variables inside init function
		self.a= 10
	def f1(self):
		# 2 instance variable inside function 
		self.b = 20
t1 = test()
t2 = test()
t1.f1()
# 3 instance variable
t1.c = 15
print(t1.__dict__)
print(t2.__dict__) 
	




