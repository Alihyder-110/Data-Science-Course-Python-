tuple = (1,2,3)
#to print tuple
print(tuple)

#to check the length of tuple
print(len(tuple))

#to access the elements of tuple
print(tuple[0])

#tuples are immutable, so we cannot change the value of tuple
#tuple[0] = 4 # This will raise an error

mypairs = [(1,10),(3,30),(5,50)]

# Normal
for tup in mypairs:
    print(tup)

# Tuple un-packing
for item1,item2 in mypairs:
    print(item1)
    print(item2)

