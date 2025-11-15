# fibonacci series
print("Fibonacci series")
user_input = int(input("Enter number of terms "))

fib = [0,1]
for i in range(user_input):
	fib.append(fib[-1]+fib[-2])
for i in fib:
	print(i,end = " ")
