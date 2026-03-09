# =================================================================
# NumPy Lecture 5: Array Reshaping and Transformation
# Developer: Muhammad Danish
# =================================================================

import numpy as np

# ### Checking Array Shape
# arr=np.array([
#     [1,2,3,4,5,6],
#     [7,8,9,10,11,12]
#     ])
# print(arr.shape)

# ### Using reshape()
# arr=np.array([1,2,3,4,5,6])
# print(arr.reshape(2,3))

# ### Automatic Shape with -1
# arr=np.array([1,2,3,4,5,6])
# print(arr.reshape(-1,2))

# ### Flattening Arrays (1D copy)
# arr = np.array([
#     [1,2,3,4,5,6],
#     [7,8,9,10,11,12]
# ])
# print(arr.flatten())

# ### Using ravel() (1D view)
# arr2 = np.array([
#     [1,2,3,4,5,6],
#     [7,8,9,10,11,12]
# ])
# rav = arr2.ravel()
# rav[0] = 99
# print(arr2)

# ### Transposing Arrays (.T)
# arr3 = np.array([
#     [1,2,3,4,5,6],
#     [7,8,9,10,11,12]
# ])
# print(arr3.T)

