import numpy as np

#random number generator
rng = np.random.default_rng()

print(rng.integers(low=1,high=7,size=(2,3)))#integer

print(np.random.uniform(low=-1,high=1,size=(2,3)))#floating point

array = np.array([1,2,3,4,5])

rng.shuffle(array)
a = rng.choice(array)
print(array)
print(a)