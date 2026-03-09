# =================================================================
# NumPy Lecture 6: Joining and Splitting Arrays
# Developer: Muhammad Danish
# =================================================================

import numpy as np

# ### Joining 1D Arrays (Concatenate)
# a = np.array([1,2,3])
# b = np.array([4,5,6])
# print(np.concatenate((a,b)))

# ### Joining 2D Arrays (axis=1)
# a = np.array([
#     [1,2,3],
#     [4,5,6]
# ])
# b = np.array([
#     [7,8,9],
#     [10,11,12]
# ])
# print(np.concatenate((a,b), axis=1))

# ### Horizontal Stacking (hstack)
# a = np.array([
#     [1,2,3],
#     [4,5,6]
# ])
# b = np.array([
#     [7,8,9],
#     [10,11,12]
# ])
# print(np.hstack((a,b)))

# ### Vertical Stacking (vstack)
# print(np.vstack((a, b)))

# ### Splitting Arrays into Parts
# arr=np.array([1,2,3,4,5,6])
# parts = np.split(arr, 2)
# print(parts)

# ### Horizontal Splitting (hsplit)
# arr=np.array([
#     [1,2,3,4,5,6],
#     [7,8,9,10,11,12]
# ])
# parts = np.hsplit(arr, 2)
# print(parts)

# ### Vertical Splitting (vsplit)
# arr=np.array([
#     [1,2,3,4,5,6],
#     [7,8,9,10,11,12]
# ])
# parts = np.vsplit(arr, 2)
# print(parts)


