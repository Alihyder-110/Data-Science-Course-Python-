import numpy as np

import numpy as np
import pandas as pd

labels = ['a', 'b', 'c', 'd']
my_list = [10, 20, 30, 40]
arr = np.array(my_list)
d={'a': 10, 'b': 20, 'c': 30, 'd': 40}

print(pd.Series(data=my_list))
print(pd.Series(data=my_list, index=labels))

print(pd.Series(my_list, labels)) # This line will raise an AttributeError because 'series' should be 'Series'

print(pd.Series(arr))
print(pd.Series(arr, labels))
print(pd.Series(d))

#DATA IN SERIES
print(pd.Series([sum, print, len]))

ser1 = pd.Series([1, 2, 3, 4], index=['USA', 'Germany', 'USSR', 'Japan'])
print(ser1)

ser2 = pd.Series([1, 2, 5, 4], index=['USA', 'Germany', 'Italy', 'Japan'])
print(ser2)

print(ser1+ser2)

print(np.random.seed(101))
print('A,B,C,D,E'.split(','))

df = pd.DataFrame(np.random.randn(5, 4), index='A B C D E'.split(), columns='W X Y Z'.split())
print(df)

print(df['W']) #this will print the column W of the dataframe df

#SQL SYNTAX NOT RECOMMENDED BECAUSE IT MAKES CONFUSION 
print(df.W) #this will also print the column W of the dataframe df

#ADDING A NEW COLUMn
#SUM OF TWO COLUMNS
df['new'] = df['W'] + df['Y']   
print(df['new'])
print(df)

#to remove column
df = df.drop('new', axis=1)
print(df)

#TO Add a Row
df.loc['F'] = [1.5, -0.5, 0.2, 1.1]
print(df)

# to remove row
df = df.drop('F', axis = 0)
print(df)

# to select row by index
print(df.iloc[0])

#to select selected
print(df.loc['C','Y'])

#Conditional Selection
print(df>0)

print(df[df>0])

print(df.loc['C','Y'])

print(df[df['W']>1])

#RESET INDEX
print(df.reset_index())

rewind = 'CA NY WY OR CO'.split()
df['states'] = rewind 

print(df.set_index('states'))

