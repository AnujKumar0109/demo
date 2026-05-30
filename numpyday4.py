import numpy as np
# arr=np.array([[1,2,3,4,5],[6,7,8,9,10]])
# print(arr.flatten())

# arr=np.array([[1,2,3,4,5],[6,7,8,9,10]])
# print(arr.ravel())

# arr=np.array([1,2,3,4,5])
# print(np.insert(arr,4,[7,8]))


# arr=np.array([[1,2,3],
#               [4,5,6]])
# print(np.insert(arr,1,[4,5,7],axis=0))


# arr=np.array([1,2,3,4,5,6])
# var=np.append(arr,7)
# print(var)

# arr=np.array([1,2,3,4,5,6])
# var=np.append(arr,[7,8,9])
# print(var)

arr=np.array([[1,2,3],
              [4,5,6]])
arr2=([[4,5,7]])
var=np.append(arr,arr2,axis=0)
print(var)