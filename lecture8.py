# =================================================================
# NumPy Lecture 8: Sorting and Searching
# Developer: Muhammad Danish
# =================================================================

import numpy as np

# ### Basic Sorting (1D Array)
# arr = np.array([40, 10, 30, 20])
# sorted_arr = np.sort(arr)
# print(sorted_arr)

# ### Sorting 2D Arrays (axis=1 and axis=0)
# arr2 = np.array([[3, 2, 1],
#                  [6, 5, 4]])
# print(np.sort(arr2, axis=1))  
# print(np.sort(arr2, axis=0)) 

# ### argsort() – Obtaining Sorted Indices
# arr = np.array([40, 10, 30, 20])
# sorted_indices = np.argsort(arr)
# print(sorted_indices)

# ### where() – Conditional Search
# arr = np.array([1, 2, 3, 4, 5, 6])
# condition = arr > 3
# result = np.where(condition)
# print(result)

# ### unique() – Finding Unique Elements
# arr = np.array([10, 20, 20, 30, 30, 30])
# unique_arr = np.unique(arr)
# print(unique_arr)

