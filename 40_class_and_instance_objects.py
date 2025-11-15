# class object and instance object

class test:
	x = 20 # class member 
	def __init__(self,a,b):
		self.a = a# instance member 
		self.b = b# instance member
	def show(self):
		print(f"a = {self.a} and b = {self.b}")
		
print(test.x)# class object

t1 = test(2,3)#instance object
print(t1.a)
print(t1.b)




