# =================================================================
# NumPy Lecture 12: Foundations for Machine Learning
# Developer: Muhammad Danish
# =================================================================

import numpy as np

# ### Data Initialize (Marks Dataset)
marks = np.array(
    [
        [45, 50, 55],
        [60, 65, 70],
        [75, 80, 85],
        [90, 95, 100],
        [105, 110, 115]
    ]
)

# ### Calculating Statistics
total_marks= np.sum(marks,axis=1)
print("Total Marks:", total_marks)

# ### Calculating Average
avg_marks=np.mean(marks,axis=1)
print("Average Marks:", avg_marks)

