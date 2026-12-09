import numpy as np
arr = np.arange(0,11)
print(arr) #this will print an array of numbers from 0 to 10

print(arr[5]) #this will print the 6th index of the array 

#GET VALUES IN RANGE
print(arr[1:5]) #this will print the values from index 1 to 4


#BROADCASTING
arr[1:5] = 50 #this will set the values from index 1 to 4 to 50
print(arr)

# Slicing
arr = np.arange(0,11)
slice_of_arr = arr[0:6] #indices 0–5 (stop 6 is exclusive): five 50s, then arr[5] is still 5
print(slice_of_arr) #this will print the slice of the array

slice_of_arr[:] = 99
print(slice_of_arr)

arr = np.arange(0,11)
slice_of_arr2 = arr.copy()
print(slice_of_arr2)

arr_b = arr.copy()[0:6]
arr_b[:] = 66
print(arr_b) 

print(arr) 

#INDEXING A 2D ARRAY 
arr_2d = np.array([[5,10,15],[20,25,30],[35,40,45]])
print(arr_2d)
print(arr_2d[1,1])
print(arr_2d[1][1:]) #this will print the second row of the array
print(arr_2d[1:][1:])
print(arr_2d[1:2])
print(arr_2d[:2]) #this will print the first two rows of the array

print(arr_2d[:2,:2]) #this will print the first two rows and first two columns of the array
print(arr_2d[-1,:2]) 
print(arr_2d[:2,1:])

# 2d zeros and shaping
arr2d = np.zeros((10,10)) #this will create a 10x10 array of zeros
print(arr2d)  

arr_length = arr2d.shape[1]
print(arr_length) #this will print the number of columns in the array

for i in range(arr_length):
    arr2d[i] = i #this will set the values of the array to the index of the row
print(arr2d) #this will print the array

arr2d = np.zeros((10,10))
arr2d = [[0,1,2,3]]
print(arr2d) #this will print the array

# for i in range(10):
#     arr2d[i] = i
# print(arr2d) 

print(arr)
print(arr+arr)
print(arr*arr)
print(arr-arr)

#Boolean Array
bool_arr = arr_2d > 5
bool_arr

