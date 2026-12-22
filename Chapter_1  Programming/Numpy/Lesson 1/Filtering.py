import numpy as np

#filter x = array[condition]

age = np.array([[16,20,25,27,20,29,30],
               [66,67,20,27,28,25,17]])

teenage = age[age<18]
print(teenage)

old = age[age>50]
print(old)

even = age[age%2==0]
print(even)

#to preserve the structure

odd = np.where(age%2==1,age,-1)
print(odd)
