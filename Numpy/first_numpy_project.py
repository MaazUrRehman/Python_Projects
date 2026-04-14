import numpy as np

# l = []
# for i in range (1,5):
#     int_list = int(input("Enter:"))
#     l.append(int_list)
# print(np.array(l))

x = np.array([1, 2, 3, 4, 5])
print(type(x))
print(x.ndim)

arr1 = np.array([[1,2,3]])
arr2 = np.array([[1,2,3], [4,6,7]])
print(arr1.ndim)
print(arr2)
print(arr2.ndim)

arr3 = np.array([[[1,2,3], [1,3,3], [1,1,3]], [[1,4,3], [3,2,3], [4,2,3]], [[1,4,3], [3,2,3], [4,2,3]]])
print(arr3)
print(arr3.ndim)

arn = np.array([1,2,3,4,5,6,7,8,9,10], ndmin=10)
print(arn)
print(arn.ndim)