'''
MINGLING : when a variable is initialized with __ its automatically change by python to _class__varibleName.
it is used for avoiding name collision by genrrating unique name for variables and functions
'''
class world:
	x = 10
	__india = 20#mingling variable
print(world.x)
print(world._world__india)