# list compression
# list of even numbers
lst1 = [2*i for i in range(1,11)]
print(f"list of even numbers : {lst1}")
lst2 = [ j for j in range(1,21) if j%2!=0]
print(f"list of odd numbers : {lst2}")

# create a list form given string and give a condition
lst = ['a', 'e', 'i' , 'o', 'u']
str = "it is a consonant"
lst3 = [k for k in str if k not in lst]
print(lst3)
