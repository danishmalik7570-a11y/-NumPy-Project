# =================================================================
# NumPy Lecture 11: Data Analysis and Filtering
# Developer: Muhammad Danish
# =================================================================

import numpy as np

# ### Data Filtering based on Conditions
# arr = np.array([10, 20, 30, 40, 50])
# filtered = arr[arr > 25]
# print(filtered)

# ### Multi-dimensional Filtering
# data = np.array([[10, 20],
#                  [30, 40],
#                  [50, 60]])

# ### Row-wise Filtering
# # Rows jahan first column > 20
# filtered_rows = data[data[:,0] > 0]
# print(filtered_rows)

# ### Column-wise Filtering
# # Columns jahan second column < 40
# filtered_columns = data[:, data[0] < 40]
# print(filtered_columns)

# ### Handling Missing Data (NaNs)
# data = np.array([10, np.nan, 20, 30, np.nan])

# ### Removing NaNs
# cleaned = data[~np.isnan(data)]
# print(cleaned)

