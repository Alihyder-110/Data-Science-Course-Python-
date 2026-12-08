print("Hello GitHub")
print(len("hello word"))
#Operators
print(5 + 3)
print(10 - 2)
print(4 * 3)
print(15 / 3)
print(10 % 3)


# Conditional statements
age = int(input("Enter your age: "))
print("You entered:", age)
if(age >= 18):
    print("You are an adult.")
elif(age >= 13):
    print("You are a teenager.")
else:
    print("You are a child.")

student_name = "AliHyder"
marks = int(input("Enter your marks: "))
if(marks>=90):
    print(student_name + " has A grade")
elif(marks>=80):
    print(student_name + " has B grade")
else:
    print(student_name + " has C grade")

first_name = "AliHyder"
print( first_name)
print(len(first_name))
print(first_name[2:])
print(first_name[:-3])
print(first_name[-3::])
print(first_name[::2])

print(first_name.upper())
print(first_name.lower())

# tuples
#Tuples are immutable (cannot be changed)
t1 = ('one',4,3,5)
print(len(t1))
t1[-1]
t1.index('one')
t1.count('one')

#sets
x= set()
x.add('ali')
x.add(2)
print(x)

# Lists
# Matrix List
lst1 = [1,2,3]
lst2 = [4,5,6]
lst3 = [7,8,9]
mtx = [lst1,lst2,lst3]
print(mtx)
print(mtx[1][1])





