# =================================================================
# NumPy Lecture 10: Saving and Loading Data
# Developer: Muhammad Danish
# =================================================================

import numpy as np

# ### Saving Data to Text Files (np.savetxt)
# arr = np.array([10, 20, 30, 40])
# np.savetxt('data.txt', arr, fmt='%d')

# ### Saving 2D Arrays with Delimiters
# arr2 = np.array([[1, 2, 3],
#                  [4, 5, 6]])
# np.savetxt('data2.txt', arr2, fmt='%d', delimiter=',')

# ### Loading Data from Files (np.loadtxt)
# loaded_arr = np.loadtxt('data.txt', dtype=int)
# print(loaded_arr)

# ### Data Processing: Marks Analysis
marks= np.array([
    [45,50,55],
    [60,65,70],
    [75,80,85],
    [90,95,100],
    [105,110,115]
])

# ### Statistics Calculation
total_mark=np.sum(marks,axis=1)
print("Total Marks:", total_mark)

avg_mark=np.mean(marks,axis=1)
print("Average Marks:", avg_mark)

max_mark=np.max(marks,axis=1)
print("Maximum Marks:", max_mark)

min_mark=np.min(marks,axis=1)
print("Minimum Marks:", min_mark)

# ### Exporting Results to CSV
np.savetxt('marks.csv',marks,fmt='%d',delimiter=',')



