import numpy as np

#Broadcasting is when two diffrent arrays with the same dimenstion or one of theri dimension is one come expand the space to form an appropriate array
#The follwoing is the multiplication table

array1 = np.array([[1,2,3,4,5,6,7,8,9]])
array2 = np.array([[1],[2],[3],[4],[5],[6],[7],[8],[9]])

print(array1*array2)