# static variable member in class
class myclass:
	a = 10 #static variable
	def __init__(self):
		self.x = 20 # instance variable
		y = 30 # local variable
		myclass.c = 40 # static variable
	@staticmethod
	def f1(self):
		myclass.d = 50 # static variable
	@classmethod
	def f2(str):
		str.e= 60 #static variable
		myclass.f= 70# static variable
myclass.g=80 #static variable

s1 = myclass()




