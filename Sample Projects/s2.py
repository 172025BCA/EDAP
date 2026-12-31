import numpy as np

# Create an array of salaries
salary = np.array([25000, 30000, 35000, 40000, 450000])

# Find average salary
average = np.mean(salary)

# Find highest salary
highest = np.max(salary)

# Find lowest salary
lowest = np.min(salary)

# Increase each salary by 10%
increased_salary = salary * 1.10

# Display results
print("Original Salaries:", salary)
print("Average Salary:", average)
print("Highest Salary:", highest)
print("Lowest Salary:", lowest)
print("Salary After 10% Increase:", increased_salary)