#Functions
# A simple print 'hello' function

def hello():
    print("hello")

hello()

def giveMeHello():
    return "hello"

result = giveMeHello()
print(result)

def evenCheck(num):
    print("I'm checking to see if {} is even!".format(num))
    print(num % 2 == 0)
evenCheck(41)

def helloYou(name="Default Name"):
    return("Hello, "+name)

# Try this with and without a name
result = helloYou()
print(result)


def addEvenOnly():
    num1 = int(input("enter first number: "))
    num2 = int(input("enter second number: "))

    if (num1 % 2 != 0) or (num2 % 2 != 0):
        return False
    else:
        return num1 + num2

x = addEvenOnly()
print(x)