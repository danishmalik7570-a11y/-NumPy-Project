# =================================================================
# NumPy Lecture 2: Multidimensional Arrays and Operations
# Developer: Muhammad Danish
# =================================================================

import numpy as np 

# ### 2D Array Creation
arr = np.array(
    [
        [1, 2, 3],
        [4, 5, 6]
    ]
)
# print(arr)

# ### Indexing and Slicing 
# print(arr[1][1])
# print(arr[:, 2])

# ### Mathematical Operations
# print(arr * 2)
# print(arr + 2)
# print(arr - 2)
# print(arr / 2)
# print(arr % 2)
# print(arr ** 2)

# ### Preset Array Creation (Zeros, Ones, etc.)
# arr = np.zeros((2, 3))
# print(arr)

# arr = np.ones((3, 3))
# print(arr)

# ### Using np.arange
# np.arange(start, stop, step)
# arr = np.arange(1, 10, 2)
# print(arr)

# ### Reshaping Arrays
# arr = np.arange(1, 10)
# print(arr)

# arr = arr.reshape(1, 3)
# print(arr)

# ### Min and Max Functions
# arr = np.array([1, 2, 3, 4, 5, 6])
# print(arr.min())
# print(arr.max())

