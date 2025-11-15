# monkey patching
class test:
	def __init__(self,x):
		self.a = x
	def get_data(self):
		print("send data to database")
	def f1(self):
		self.get_data()
	def f2(self):
		self.get_data()
t1 = test(4)
print("before monkey patching")
t1.f1()
t1.f2()
def get_new_data(self):
	print("fetch data form test data")
test.get_data = get_new_data
print("After monkey patching ..")
t1.f1()
t1.f2()

