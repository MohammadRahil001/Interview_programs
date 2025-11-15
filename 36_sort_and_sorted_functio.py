#sorted function
t1 = [9,8,7,6,5,4,3,2,1]
s_t1 = sorted(t1)
print(s_t1,"type s_t1 : ", type(s_t1))

# sort function
t2 = [5,4,3,2,1,9,8,7,6]
t2.sort()
print(t2,"type t2 : ", type(t2))

t2.append(6)# not in sort manner
print(t2)
'''
# to add in sorted manner
from sortedcontainers import SortedList
t3 = SortedList(t2)
l3.add(6)
print(t3)
'''