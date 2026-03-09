# =================================================================
# Final NumPy Project: Comprehensive Student Marks Analysis
# Developer: Muhammad Danish
# =================================================================

import numpy as np

# ### Initialize Student Marks Matrix
marks=np.array([
    [50,60,70,80,90,100],
    [60,70,80,90,100,110],
    [70,80,90,100,110,120],
    [80,90,100,110,120,130],
    [90,100,110,120,130,140]
])

# ### Statistics Calculation
print("Total Marks per Student:", np.sum(marks,axis=1))
print("Average Marks per Student:", np.mean(marks,axis=1))
print("Highest Marks per Student:", np.max(marks,axis=1))
print("Lowest Marks per Student:", np.min(marks,axis=1))

# ### Exporting and Importing Data
np.savetxt('marks.csv',marks,fmt='%d',delimiter=',')
loaded_mark=np.loadtxt('marks.csv',dtype=int,delimiter=',')

# ### Filtering Data
filtered_mark=loaded_mark[loaded_mark>80]
print("Marks Greater than 80:", filtered_mark)

# ### Advanced Matrix Operations
top_mark_indices=np.argmax(marks,axis=1)
transformed_mark=np.dot(marks,marks.T)

# ### Similarity Calculations (Linear Algebra)
# Cosine-like similarity or Dot product based relations
cos_similar_mark=np.dot(marks,marks.T)/(np.linalg.norm(marks)*np.linalg.norm(marks.T))
sin_similar_mark=np.dot(marks,marks.T)/(np.linalg.norm(marks)*np.linalg.norm(marks.T))
exp_similar_mark=np.exp(np.dot(marks,marks.T)/(np.linalg.norm(marks)*np.linalg.norm(marks.T)))

print("Exponential Similarity Result:\n", exp_similar_mark)
