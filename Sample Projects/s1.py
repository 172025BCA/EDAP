import numpy as np

# Create an array of student marks
marks = np.array([85, 90, 75, 60, 95, 80])

# Find total marks
total = np.sum(marks)

# Find average marks
average = np.mean(marks)

# Find highest mark
highest = np.max(marks)

# Find lowest mark
lowest = np.min(marks)

# Display results
print("Student Marks:", marks)
print("Total Marks:", total)
print("Average Marks:", average)
print("Highest Mark:", highest)
print("Lowest Mark:", lowest)