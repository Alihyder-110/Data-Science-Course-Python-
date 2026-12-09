from random import random 

import numpy as np
my_list = [1, 2, 3, 4, 5]
my_array = np.array(my_list)
print(my_array)

#NUMPY FUNCTIONS, Arrays, Zeros, Linspace, Eye, Random Numbers

print(np.arange(0,11,2)) #this will print the even numbers from 0 to 10

print(np.zeros(5)) #this will print an array of 5 zeros

print(np.zeros((5,3))) #this will print an array of 5 zeros

print(np.arange(1, 10, 2)) #this will print the odd numbers from 1 to 9

print(np.linspace(0, 10, 5)) #this will print 5 evenly spaced numbers between 0 and 10
print(np.linspace(0, 10, 50, endpoint=False)) #this will print 50 evenly spaced numbers between 0 and 10, excluding the

#EYE FUNCTION
print(np.eye(3)) #this will print a 3x3 identity matrix

#RANDOM NUMBERS

print(np.random.random((2,3))) #this will print a 2x3 array of random numbers between 0 and 1
print(np.random.rand(2,3)) #this will print a 2x3 array of random numbers between 0 and 1

print(np.random.rand(5, 5)) #this will print a 5x5 array of random numbers between 0 and 1

#RANDN 

print(np.random.randn(2)) #this will print a 2x1 array of random numbers from a standard normal distribution
print(np.random.randn(5, 5)) #this will print a 5x5 array of random numbers from a standard normal distribution

#RANDOM INTEGERS
print(np.random.randint(0,100)) #this will print a random integer between 0 and 99

print(np.random.randint(0,100, size=5)) #this will print an array of 5 random integers between 0 and 99

print(np.random.randint(0,100, size=(5,5))) #this will print a 5x5 array of random integers between 0 and 99

# Array Attributes AND Methods
arr = np.arange(50) #this will create an array of numbers from 0 to 49
print(arr)       #this will print an array of numbers from 0 to 49
print(arr.shape) #this will print the shape of the array
print(arr.dtype) #this will print the data type of the array

renarr =np.random.randint(0,50,10) 
print(renarr) #this will print an array of 10 random integers between 0 and 49

print(arr.reshape(5,5,2)) #this will reshape the array into a 5x5x2 array

#ARG MIN,MAX AND ALSO MAX AND MIN VALUES
print(arr.argmax()) #this will print the index of the maximum value in the array
print(arr.max()) #this will print the maximum value in the array

print(arr.reshape(1,50))  #this will reshape the array into a 1x50 array

