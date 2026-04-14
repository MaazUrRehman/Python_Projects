import numpy as np

# x = np.array([[1,2,3,4],[1,2,3,4]])
# print(x)
# print(x.shape)

# x = np.array([1,2,3,4], ndmin=5)
# print(x)
# print(x.shape)

# y = np.array([1,2,3,4,5,6,7,8,9,10,11,12])
# z = y.reshape(4, 3)
# print(z)


# y = np.array([1,2,3,4,5,6,7,8,9,10,11,12])
# z = y.reshape(2, 3, 2)
# print(z)

# y = np.array([1,2,3,4,5,6,7,8,9,10,11,12, 13,14,15,16,17,18,19,20,21,22,23,24])
# z = y.reshape(2, 3, 2, 2)
# print(z)
# o = z.reshape(-1)
# print(o)

# Broadcasting
# var1 = np.array([1,2,3])
# var2 = np.array([[1],[2],[3]])
# print(var1)
# print(var1.shape)
# print()
# print(var2)
# print(var2.shape)
# print()
# print(var1+var2)
# print((var1+var2).shape)


# var1 = np.array([[1],[2]])
# var2 = np.array([[1,2,3],[2,4,6]])
# print(var1)
# print(var1.shape)
# print()
# print(var2)
# print(var2.shape)
# print()
# print(var1+var2)
# print((var1+var2).shape)

#indexing & slicing
# x = np.array([1,2,3,4,5,6,7,8,9])
# print(x[0])
# print(x[-5])
# print(x[4:8])
# print(x[:7])
# print(x[3:])
# print(x[::2])
# print(x[1:7:2])
# print(x[-3:])

#iterations
# x = np.array([1,2,3,4,5,6,7,8,9,10])
# for i in x:
#     print(i*2)

# for i in range(len(x)):
#     print(x[i]*2)

# x = np.array([[1,2,3],[4,5,6]])
# for i in x:
#     for j in i:
#         print(j)


# x = np.array([[[1,2,3],[4,5,6], [7,8,9]]])
# for i in x:
#     for j in i:
#         for k in j:
#             print(k*5)


# x = np.array([[[1,2,3],[4,5,6], [7,8,9]]])
# for i in np.nditer(x):
#     print(i)


# x = np.array([[[1,2,3],[4,5,6], [7,8,9]]])
# for i in np.ndenumerate(x):
#     print(i)


# x = np.array([[[1,2,3],[4,5,6], [7,8,9]]])
# for i,d in np.ndenumerate(x):
#     print(i)

x = np.array([1,2,3,4])
copy = x.copy()
print(x)
print(copy)
copy[0] = 100
print(x)
print(copy)

print('---')
y = np.array([1,2,3,4])
view = y.view()
print(y)
print(view)
view[0] = 100
print(y)
print(view)