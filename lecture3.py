# =================================================================
# NumPy Lecture 3: Array Operations, Indexing and Slicing
# Developer: Muhammad Danish
# =================================================================

import numpy as np

# ### Basic Array Arithmetic (Element-wise)
# arr = np.array([1, 2, 3, 4, 5, 6])
# print(arr)
# print(type(arr))

# ### Arithmetic Operations
# arr= np.array([1, 2, 3, 4, 5, 6])
# print(arr + 2)
# print(arr - 2)
# print(arr * 2)
# print(arr / 2)
# print(arr % 2)
# print(arr ** 2)

# ### Operations with Two Arrays 
# a=np.array([1,2,3])
# b=np.array([4,5,6])
# print(a+b)
# print(a-b)
# print(a*b)
# print(a/b)
# print(a%b)
# print(a**b) 

# ### Indexing (1D Array)
# arr = np.array([1, 2, 3, 4, 5, 6])
# print(arr[-1])

# ### Slicing (1D Array)
# arr = np.array([1, 2, 3, 4, 5, 6])
# print(arr[1:4])
# print(arr[:3])
# print(arr[2:])

# ### Indexing (2D Array)
# arr=np.array(
#     [
#         [1,2,3],
#         [4,5,6]
#     ]
# )
# print(arr[0][0])

# ### Slicing/Accessing Specific Elements (2D Array)
# arr=np.array(
#     [
#         [1,2,3],
#         [4,5,6]
#     ]
# )
# print(arr[0][1])
# print(arr[1][2])

# ### Boolean Indexing
# arr = np.array([1, 2, 3, 4, 5, 6])
# print(arr > 3)
