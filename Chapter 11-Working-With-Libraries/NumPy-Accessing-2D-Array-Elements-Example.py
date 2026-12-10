# Import NumPy
import numpy as np

# Step 1: Create a NumPy array
array = np.array([1, 2, 3, 4, 5], [6, 7, 8, 9, 10])

# Step 2: Print specific elements in the array

# Output: “2nd element in the 1st row: 2”
print("2nd element in the 1st row: ", array[0,1])

# Output: “2nd element in the 2nd row: 7”
print("2nd element in the 2nd row: ", array[1,1])

# Output: “4th element in the 1st row: 4”
print("4th element in the 1st row: ", array[0,3])

# Output: “4th element in the 2nd row: 9”
print("4th element in the 2nd row: ", array[1,3])