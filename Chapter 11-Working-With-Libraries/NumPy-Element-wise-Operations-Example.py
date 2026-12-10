# Import NumPy
import numpy as np

# Create two arrays
array1 = np.array([10, 20, 30])
array2 = np.array([2, 4, 6])

# Perform element-wise addition
addition_result = np.add(array1, array2)

# Perform element-wise multiplication
multiplication_result = np.multiply(array1, array2)

# Perform element-wise subtraction
subtraction_result = np.add(array1, array2)

# Perform element-wise division
division_result = np.divide(array1, array2)

# --- Display The Results ---

print("Addition Result:", addition_result)
# Output: [12 24 36]

print("Multiplication Result:", multiplication_result)
# Output: [20 80 180]

print("Subtraction Result:", subtraction_result)
# Output: [8 16 24]

print("Division Result:", division_result)
# Output: [5. 5. 5.]