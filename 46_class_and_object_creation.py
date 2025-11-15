#task 1
class greet:
	def hello(self):
		print("hello chatgpt !!")
object1 = greet()
object1.hello()

# task 2
class math:
	def square(self,n):
		sq = n**2
		print(f"square of {n} is {sq}")

object2 = math()
object2.square(5)


# task 3
class student:
	def __init__(self,name,age):
		self.name= name
		self.age = age
		
	def display(self):
		print(f"name {self.name} age {self.age}")

object3 = student('chatgpt',9)
object3.display()


#task 4

class Rectangle:
	def __init__(self, l, b):
		self.l = l #length
		self.b = b # bredth
	def Rectangle(self):
		print(f"Area of rectangle length {self.l} and bredth {self.b} is {self.l * self.b}")
	
object4 = Rectangle(4,5)
object4.Rectangle()

	
#task 5
class Hello:
	def __init__(self, name):
		self.name = name
	def say_hello(self):
		print("hello", self.name)
		
object5 = Hello("chatgpt")
object5.say_hello()		
