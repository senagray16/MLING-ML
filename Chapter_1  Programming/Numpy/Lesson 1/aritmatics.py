import numpy as np

array = np.array([1,2,3])

#scalar arimatics
print(array+1)
print(array*2)
print(array/2)
print(array-5)
print(array**2)

#vector arimatics
print(np.round(array/2))
print(np.pi**(array))

#Element-wise arithmatics
array2 = np.array([4,5,6])
print(array+array2)
print(array/array2)