import numpy as np


# var = np.array([1, 2, 3, 4])
# add3 = var + 3
# print(add3) 

# var = np.array([1, 2, 3, 4])
# sub3 = var - 3
# print(sub3) 

# var = np.array([1, 2, 3, 4])
# mul3 = var * 3
# print(mul3) 

# var = np.array([1, 2, 3, 4])
# div3 = var / 3
# print(div3) 

# var = np.array([1, 2, 3, 4])
# div3 = var % 3
# print(div3) 


# var1 = np.array([10, 20, 30, 40])
# var2 = np.array([50, 20, 20, 30])
# res = var1 + var2
# print(res)


# var1 = np.array([10, 20, 30, 40])
# var2 = np.array([50, 20, 20, 30])
# res = var1 - var2
# print(res)


# var1 = np.array([10, 20, 30, 40])
# var2 = np.array([50, 20, 20, 30])
# res = var1 * var2
# print(res)


# var1 = np.array([10, 20, 30, 40])
# var2 = np.array([50, 20, 20, 30])
# res = var1 / var2
# print(res)


# var1 = np.array([10, 20, 30, 40])
# var2 = np.array([50, 20, 20, 30])
# res = var1 % var2
# print(res)

# var1 = np.array([10, 20, 30, 40])
# var2 = np.array([50, 20, 20, 30])
# res = np.add(var1, var2)
# print(res)


# var1 = np.array([10, 20, 30, 40])
# var2 = np.array([50, 20, 20, 30])
# res = np.subtract(var1, var2)
# print(res)


# var1 = np.array([10, 20, 30, 40])
# var2 = np.array([50, 20, 20, 30])
# res = np.multiply(var1, var2)
# print(res)


# var1 = np.array([10, 20, 30, 40])
# var2 = np.array([50, 20, 20, 30])
# res = np.divide(var1, var2)
# print(res)


# var1 = np.array([10, 20, 30, 40])
# var2 = np.array([50, 20, 20, 30])
# res = np.mod(var1, var2)
# print(res)


# var1 = np.array([10, 20, 30, 40])
# var2 = np.array([5, 2, 2, 3])
# res = np.power(var1, var2)
# print(res)


# var1 = np.array([10, 20, 30, 40])
# var2 = np.array([50, 20, 20, 30])
# res = np.reciprocal(var1, var2)
# print(res)


# var21 = np.array([[1, 2, 3, 4], [1, 2, 3, 4]])
# var22 = np.array([[5, 2, 2, 3], [2, 3, 5, 2]])
# res = np.add(var21, var22)
# print(var21)
# print("+")
# print(var22)
# print("=")
# print(res)


var = np.array([1,5,23,12,65,23,78,34,100,230])
print(np.min(var))
print(np.max(var))
print(np.argmin(var))
print(np.argmax(var))
print(np.mean(var))
print(np.median(var))
print(np.std(var))  #standard deviation
print(np.var(var))  #variance
print(np.sort(var))  #sort array
print(np.sum(var))   #sum of all elements
print(np.sqrt(var))  #square root of each element
print(np.sin(var))   #sine of each element
print(np.cos(var))   #cosine of each element
print(np.tan(var))   #tangent of each element
print(np.log(var))   #logarithm of each element
print(np.cumsum(var))   #cumulative sum of all elements

# var2d = np.array([[1,2,3],[4,5,6],[14,65,56]])
# print(np.min(var2d, axis=0))  #column wise minimum
# print(np.min(var2d, axis=1))  #row wise minimum