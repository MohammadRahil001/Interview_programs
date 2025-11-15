#class decoretors
class calculator:
	def __init__(self,func):
		self.function=func
		
	def __call__(self,*t,**d):
		result = self.function(*t,**d)
		return result**2
			

@calculator
def add(a,b):
	return a+b

print(add(10,20))


#decorators example
class AccessControl:
    def __init__(self, func):
        self.func = func
        self.allowed_users = ['admin', 'manager']  # define allowed roles

    def __call__(self, user_role, *args, **kwargs):
        if user_role not in self.allowed_users:
            print(f"Access Denied for role: {user_role}")
            return None
        print(f"Access Granted for role: {user_role}")
        return self.func(*args, **kwargs)

@AccessControl
def view_sensitive_data():
    return "🔐 Secret: Top-level data exposed."

view_sensitive_data("guest")   # denied
view_sensitive_data("admin")  # granted





