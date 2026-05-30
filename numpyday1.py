import numpy as np  #areas short name

#1D Array in numpy
# arr=np.array([10,20,30,40])
# print(arr)
# print(arr.shape)
# print(arr.size)
# print((type(arr)))



# #2D Array in numpy
# arr1=np.array([[10,20,30,40],[50,60,70,80]])
# print(arr1)
# print(arr1.shape)
# print(arr1.size)
# print((type(arr1)))


# Areas of zero ones and a range
# zeros =np.zeros((2,3))
# ones=np.ones((2,2))
# range_array=np.arange(1,10,2)

# print("Zeroes:\n",zeros)
# print("Ones:\n",ones)
# print("Range:\n",range_array)


# To reshape the arraay
# arr=np.arange(1,10)
# print(arr)
# reshaped=arr.reshape(3,3)
# print(reshaped)



# #3D Array in numpy
# arr3=np.array([[[10,20,30,40],[50,60,70,80]]])
# print(arr3)
# print(arr3.shape)
# print(arr3.size)
# print((type(arr3)))
# print(arr3.dtype)



# # Basic Math Operation
# a=np.array([1,2,3,4,5])
# b=np.array([10,20,30,40,50])

# print(a + b)
# print(a - b)
# print(a * b)
# print(a / b)


##indexing and slicing in numpy
# arr=np.array([10,20,30,40,50])
# print(arr[0])
# print(arr[4])
# print(arr[1:5])

# #Function in numpy
# arr=np.array([1,2,3,4,5,6])
# print(np.sum(arr))
# print(np.mean(arr))
# print(np.max(arr))


# # Spacing in numpy
# print(np.arange(0, 10, 2))
# print(np.linspace(0, 1, 5))
# print(np.logspace(1, 3, 3))


# Basic 1D slicing
arr=np.array([10,20,30,40,50])
print(arr[1:4])
# print(arr[::2])
# print(arr[::-1])

# 2D array slicing
# arr2d = np.array([[10, 20, 30, 40],
#                [50, 60, 70, 80],
#                [90, 100, 110, 120]])
# print(arr2d[1:, 1:])
# print(arr2d[:, 0])
# print(arr2d[0])





# arr=np.arange(1,11)
# reshaped=arr.reshape(2,5)
# print(reshaped)