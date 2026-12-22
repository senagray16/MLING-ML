import numpy as np

#comparisn operatots

array = np.array([55,90,100,50,45,44])

print(array>50)
array[array>50] = 1
array[array<50] = 0
print(array)