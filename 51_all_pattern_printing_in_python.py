# pattern printing in python
def pattern1():
	print("Pattern 1 ")
	for i in range(5):
		for j in range(i+1):
			print("@",end=" ")
		print("")
pattern1()

def pattern2():
	print("\nPattern 2 ")
	for i in range(1,6):
		for j in range(1,i+1):
			print(j,end=" ")
		print("")
pattern2()

def pattern3():
	print("\nPattern 3")
	num = 1
	for i in range(1,6):
		for j in range(i):
			print(num,end = " ")
			num+=1
		print(" ")
pattern3()	

def pattern4():
	print("\n Pattern 4")
	n= 65
	for i in range(1,6):
		for j in range(0,i):
			print(chr(n),end = " ")
		n+=1
		print("")
pattern4()

def pattern5():
	print("\n Pattern 5 ")
	n = 65
	for i in range(5,0,-1):
		for j in range(i):
			print(chr(n),end = " ")
		n+=1
		print("")
pattern5()
		


def pattern6():
	print("\n Pattern 6")
	n = 65
	for i in range(5):
		for j in range(i,6):
			print("#",end=" ")
		
		for k in range(i+1):
			print(chr(n),end = " ")
		for k in range(i):
			print(chr(n),end=" ")
		n+=1
		print("")
pattern6()

def pattern7():
	print("\n Pattern 7")
	n = 65
	for i in range(5):
		for j in range(i+1):
			print(chr(n),end=" ")
			n+=1
		print("")
pattern7()


def pattern8():
	print("\n Pattern 8")
	n = 65
	for i in range(5):
		for j in range(i,5):
			print("#",end = " ")
		for k in range(i+1):
			print(chr(n),end=" ")
			n+=1
		print("")
pattern8()

def pattern9():
	print("\n Pattern 9")
	n = 65
	for i in range(5):
		for j in range(i,5):
			print(" ",end=" ")
		for k in range(i+1):
			print(chr(n),end = " ")
			n+=1
		for k in range(i):
			
			print(chr(n),end = " ")
			n+=1
		n =65	
		print("")

pattern9()

def pattern10():
	print("\n Pattern 10")
	n = 65
	for i in range(5):
		for k in range(i,5):
			print("",end=" " )
		for j in range(i+1):
			print(chr(n),end = " ")
			n+=1
		n =65
		print("")
pattern10()


def pattern11():
	print("\n Pattern 11")
	n = 65
	for i in range(5):
		for j in range(i+1):
			print(chr(n),end = " ")
			n+=1
		print("")
pattern11()

def pattern12():
	for i in range(5):
		for j in range(i,5):
			print("  ",end="  ")
		for k in range(i+1):
			print("@",end=" ")
		for k in range(i):
			print("@",end=" ")
		print("")
pattern12()

def pattern13():
	print("\n Pattern 13")
	for i in range(5):
		for j in range(i,5):
			print(" ", end = " ")
		for k in range(i+1):
			print("@",end=" ")
		print("")
pattern13()



def pattern14():
	print("\n Pattern 14")
	for i in range(5):
		for j in range(i+1):
			print(" ",end=" ")
		for k in range(i,5):
			print("@",end="")
		print("")
	for m in range(5):
		for n in range(m,5):
			print(" ",end =" ")
		for l in range(m+1):
			print("@",end="")
		print("")
	
pattern14()


def pattern15():
	print("\n Pattern 15 Butterfly pattern")
	print("wrong print due to terminal a take more space but " " take less space ")
	for i in range(5):
		for j in range(i+1):
			print("@",end="")
		for j in range(i,5):
			print(" ",end="")
		for k in range(i+1,5):
			print(" ",end="")
		for j in range(i+1):
			print("@",end="")		
		print("")
	for i in range(4):
		for j in range(4,i,-1):
			print("@",end="")
		for j in range(i+1):
			print(" ",end = "")
		for k in range(i):
			print(" ",end="")
		for k in range(4,i,-1):
			print("@",end=" ")
		print()		
pattern15()
	

def pattern16():
	print("\n Pattern 16 same as 15")
	print("Easy way to crate butterfly pattern")
	n =5
	# i = 1 to 5 (upper half)
	for i in range(1, n+1):
	 	  print('@' * i, end='')
	 	  print(' ' * (2*(n - i)), end='')
	 	  print('@' * i)
     # i = 5 to 1 (lower half)
	for i in range(n, 0, -1):
	 	  print('@' * i, end='')
	 	  print(' ' * (2*(n - i)), end='')
	 	  print('@' * i)

pattern16()

def pattern17():
	print("\n Pattern 17")
	for i in range(1,6):
		for j in range(i+1):
			print(" ",end=" ")
		for k in range(i,6):
			print("*",end=" ")
		print("")
pattern17()



def pattern18():
	print("\n Pattern 18")
	for i in range(6):
		n=1
		for j in range(i,5):
			print(" ",end=" ")
		for k in range(i):
			print(n,end=" ")
			n+=1
		for k in range(i+1):
			print(n,end=" ")
			n+=1
		
		print()

pattern18()




def pattern19():
	print("\n Pattern 19")
	n= 5
	p=5
	for i in range(n):
		k=p
		for j in range(i+1):
			print(" ",end=" ")
		for j in range(i,n):
			print(k,end=" ")
			k-=1
		p-=1
		print("")	
pattern19()


def pattern20():
	print("\n Patterns 20")
	n = 5
	p = 1
	for i in range(n-1):
		for j in range(i,n):
			print(" ",end=" ")
		for k in range(i):
			print(p,end=" ")
		for k in range(i+1):
			print(p,end=" ")
		p+=1
		print("")
	for i in range(n):
		for j in range(i+1):
			print(" ",end=" ")
		for k in range(i,n):
			print(p,end=" ")
		for k in range(i+1,n):
			print(p,end=" ")
		p+=1
		
		print("")
pattern20()
		



def pattern21():
	print("\n Patterns 21")
	n = 5
	p = 1
	for i in range(n-1):
		for j in range(i,n):
			print(" ",end=" ")
		for k in range(i):
			print(p,end=" ")
		for k in range(i+1):
			print(p,end=" ")
		p+=1
		print("")
	for i in range(n):
		for j in range(i+1):
			print(" ",end=" ")
		for k in range(i,n):
			print(p,end=" ")
		for k in range(i+1,n):
			print(p,end=" ")
		p-=1
		
		print("")
pattern21()
		

def pattern22():
	print("\n Pattern 22")
	n = 65
	for i in range(5):
		for j in range(i+1):
			print(chr(n),end=" ")
		n +=2
		print()
pattern22()


def pattern23():
	print("\n Pattern 23")
	n = 5
	for i in range(n):
		for o in range(i+1):
			print(" ",end=" ")
		for j in range(i ,n):
			if i%2==0:
				print("Z",end=" ")
			else:
				print("0",end=" ")
		for j in range(i ,n-1):
			if i%2==0:
				print("Z",end=" ")
			else:
				print("0",end=" ")
		print()
pattern23()
				
		
def pattern24():
	print("\n Pattern 24")
	n = 65
	for i in range(0,5):
		for j in range(i,5):
			print("_",end=" ")
		for k in range(i):
			print(chr(n),end=" ")
			n+=1
		for k in range(i+1):
			print(chr(n),end=" ")
			n+=1
		print("")
pattern24()


def pattern25():
	print("\n Pattern 25")
	n= 5
	for i in range(n):
		p = 69
		for j in range(i+1):
			print("_",end=" ")
		for k in range(i,n):
			print(chr(p),end=" ")
			p-=1
		p= 69
		print()

pattern25()


def pattern26():
	print("\n Pattern 26")
	n = 5
	k = 69
	for i in range(n):
		p = k
		for j in range(i+1):
			print("_",end=" ")
		for j in range(i,n):
			print(chr(p),end=" ")
			p-=1
		k-=1
		print()
		p=69
		p-=1
pattern26()

def pattern27():
	n = 5
	k = 69
	for i in range(n):
		p=k
		for j in range(i,n):
			print("_",end=" ")
		for l in range(i):
			print(chr(p),end=" ")
			p+=1
		for l in range(i+1):
			print(chr(p),end=" ")
			p-=1
		print()
		k-=1
	
pattern27()	

def pattern28():
	print("\n Pattern 28")
	n= 5
	
	for i in range(n):
		k=65
		for j in range(i,n):
			print("_",end=" ")
		for l in range(i):
			print(chr(k),end = " ")
			k+=1
		for l in range(i+1):
			print(chr(k),end=" ")
			k-=1
		print()
pattern28()
			
def pattern29():
			print("\n Pattern29")
			s = 'CODER'
			n = len(s)
			for i in range(n):
				for j in range(i+1):
					print(s[i],end=" ")
				print()
pattern29()			
			

def pattern30():
	print("\n Pattern 30")
	s = 'CODER'
	n= len(s)
	for i in range(n):
		for j in range(i+1):
			print(s[j],end=" ")
		print()
pattern30()

def pattern31():
			print("\n Pattern 31")
			s = 'CODER'
			n = len(s)
			p = n -1
			for i in range(n):
				for j in range(i+1):
					print(s[p],end=" ")
				p-=1
				print()
pattern31()

def pattern32():
						print("\n pattern 32")
						s = ' CODER'
						n = len(s)
						k = n-1
						for i in range(n):
							p = k
							for j in range(i):
								print(s[p],end=" ")
								p-=1
							p+=1
						print()
pattern32()


def pattern33():
	n = 5
	print("\n Pattern 33")
	for i in range(n):
		for j in range(n):
			print("*",end="")
		print()
pattern33()

def pattern34():
	print("\n Pattern 34")
	n = 5
	for i in range(n):
		for j in range(n):
			if j ==0 or j== n-1:
				print("*",end=" ")
			else:
				print("_",end=" ")
		print()
pattern34()

def pattern35():
	print("\n Pattern 35")
	n = 9
	for i in range(n):
		for j in range(n):
			if i==n//2 or j==n//2:
				print("#",end=" ")
			else:
				print("_",end =" ")
		print()

pattern35()

def pattern36():
	print("\n Pattern 36")
	n = 9
	for i in range(n):
		for j in range(n):
			if i==j or i+j==n-1:
				print("*",end=" ")
			else:
				print("_",end=" ")
		print()
pattern36()

def pattern37():
	print("\n Pattern 33")
	n = 9
	for i in range(n):
		for j in range(n):
			if i == 0 or i == n-1 or j ==0 or j ==n-1:
				print("*",end=" ")
			else:
				print("_",end=" ")
		print()
pattern37()


def pattern37():
			print("\n Pattern37")
			n = 9
			for i in range(n):
				for j in range(n):
					if i == j or i == n-1 or j ==0:
						print("*",end=" ")
					else:
						print("_",end=" ")
				print()
pattern37()


def pattern38():
	print("\n Pattern 38")
	n = 9
	for i in range(n):
		for j in range(n):
			if i == 0 or j ==0 or i+j==n-1:
				print("*",end=" ")
			else:
				print("_",end=" ")
		print()
pattern38()

def pattern39():
	print("\nPattern 39")
	n = 9
	for i in range(n):
		for j in range(i,n):
			print("_",end=" ")
		for k in range(i):
			if k==0 or i == n-1:
				print("*",end= " ")
			else:
				print("_",end=" ")
		for k in range(i+1):
			if i == k or i == n-1:
				print("*",end=" ")
			else:
				print("_",end=" ")
		print()
pattern39()

def pattern40():
	print("\n Pattern 40")
	n = 9
	for i in range(n):
		for j in range(i,n):
			print("_",end=" ")
		for k in range(i):
			if k==0 :
				print("*",end= " ")
			else:
				print("_",end=" ")
		for k in range(i+1):
			if i == k:
				print("*",end=" ")
			else:
				print("_",end=" ")
		print()
		
	for i in range(n):
		for j in range(i):
			print("_",end=" ")
		for k in range(i,n):
			if k==i:
				print("*",end= " ")
			else:
				print("_",end=" ")
		for k in range(i,n-1):
			if k == n-2:
				print("*",end=" ")
			else:
				print("_",end=" ")
		print()
	

pattern40()







													