import numpy as np

array = np.array([1,2,3,4])
array *=2

print(type(array))
print(array)

array2 = np.array([[["A","B","C"],["D","E","F"],["G","H","I"]],
                   [["J","K","L"],["M","N","O"],["P","Q","R"]],
                   [["S","T","U"],["V","W","X"],["Y","Z"," "]]])
print(array2.ndim)
print(array2)

print(array2[0,0,0]+array2[2,0,0]+array2[2,0,0])

#slicing
#also have a row selction

arra3 = np.array([[1,2,3],
                  [4,5,6],
                  [7,8,9]])

print(arra3[:,-1])
print(arra3[0:2,0:1])