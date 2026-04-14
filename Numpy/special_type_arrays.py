import numpy as np

#zero array
# zero_array = np.zeros(5)
# zero_array_2D = np.zeros((5,2))
# print(zero_array)
# print(zero_array_2D)

#ones array
# ones_array = np.ones(5)
# ones_array_2D = np.ones((5,2))
# print(ones_array)
# print(ones_array_2D)

#empty array
# empty_array = np.empty(5)
# empty_array_2D = np.empty((5,2))
# print(empty_array)
# print(empty_array_2D)

#range array
# range_array = np.arange(4)
# range_array_2 = np.arange(1,10)
# print(range_array)
# print(range_array_2)

#diagonal array
# diagonal_array = np.eye(3)
# diagonal_array_2 = np.eye(3,5)
# print(diagonal_array)
# print(diagonal_array_2)

#linspace array
# linspace_array = np.linspace(0,10,5)
# linspace_array = np.linspace(0,20,11)
# print(linspace_array)

#random array
# random_array = np.random.rand(5)
# random_array_2D = np.random.rand(3,4)
# print(random_array)
# print(random_array_2D)

#random integer array
# random_array = np.random.randn(5)
# random_array_2D = np.random.randn(3,4)
# print(random_array)
# print(random_array_2D)

#random integer array
# random_array = np.random.ranf(5)
# print(random_array)


#random array with range
# random_array = np.random.randint(5,10,4)
# random_array_2D = np.random.randint(5,10,(3,4))
# print(random_array)
# print(random_array_2D)

#datatype
x = np.array([1,2,3,4])
print(x.dtype)
x = np.array([1,2,3,4], dtype = np.int8)
print(x.dtype)
x = np.array([1,2,3,4], dtype = "f")
print(x.dtype)
x = np.array([1,2,3,4])
y = x.astype(float)
print(x)
print(y)
print(x.dtype)
print(y.dtype)

