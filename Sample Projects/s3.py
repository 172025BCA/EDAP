import numpy as np

# Create an array from 1 to 20
arr = np.arange(1, 21)

# Display the array
print("Original Array:", arr)

# First five elements
print("First Five Elements:", arr[:5])

# Last five elements
print("Last Five Elements:", arr[-5:])

# Elements at index 5 to 14
print("Elements at Index 5-14:", arr[5:15])

# Square of each element
print("Square of Each Element:", arr ** 2)