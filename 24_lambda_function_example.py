# lambda function
f = lambda a,b : a+b
r = f(4,8)
print(r)

# find multiple using lambfa
print((lambda a,b:a*b)(10,20))

# find factorial using lambda 
f = lambda n : 1 if n == 0 else n*f(n-1)
print(f(5))

