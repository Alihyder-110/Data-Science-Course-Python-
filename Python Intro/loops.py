# LOOPS
seq = [1, 2, 3, 4, 5]
print(seq)
for item in seq:
     print(item) #this shows the items in the list

# print(item) #this shows the number of items
for item in seq:
    print(item + item) #here it will double the items

#now if i want to print the message or anything at that number
for item in seq:
     print("Welcome to the world of python")

alp = ['a', 'b', 'c', 'd', 'e']
print(seq+alp) #this will combine the two lists

com = seq + alp
print(com)#this will print the combined list
print(seq)
print(alp)
alp.append('f') #this will add the item to the list
print(alp)
alp.pop(5) #this will remove the item from the list
print(alp)

#you can call it the loops in dictionary
ages = {"Sam":3,"Frank":4,"Dan":29}

for key in ages:
    print("This is the key")
    print(key)
    print("This is the value")
    print(ages[key])
    print("\n")

i = 1
while i < 5:
    print('i is: {}'.format(i))
    i = i+1

# RANGE FUNCTION
# range() can quickly generate integers for you, based on a starting and ending point

# Note that its a generator:
range(8)

list(range(8))

for i in range(8):
    print(i)

# Start and ending
range(1,10)

# Third argument for step-size
range(0,10,2)