# =================================================================
# NumPy Lecture 4: Advanced Array Creation and Data Types
# Developer: Muhammad Danish
# =================================================================

import numpy as np

# ### Basic Array
# arr = np.array([1, 2, 3, 4, 5, 6])
# print(arr)

# ### Using np.full()
# arr = np.full((3,2),5)
# print(arr)

# ### Identity Matrix with np.eye()
# arr = np.eye(4)
# print(arr)

# ### Evenly Spaced Numbers with np.linspace()
# arr=np.linspace(1,10,5)
# print(arr)

# ### Random Array Generation
# arr=np.random.rand(3,2)
# print(arr)

# ### Specifying Data Types (dtype)
arr=np.array([1,2,3,4,5,6],dtype=np.float64)
print(arr)
print(type(arr))
