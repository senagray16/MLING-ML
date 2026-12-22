import numpy as np

#agregate funciton

array = np.array([[1,2,3,4],
                 [5,6,7,8]])

print(np.sum(array))
print(np.mean(array))
print(np.std(array))
print(np.var(array))
print(np.min(array))
print(np.max(array))
print(np.argmin(array))
print(np.argmax(array))
print(np.sum(array,axis=0))#addes by column
print(np.sum(array,axis=1))#addes by row