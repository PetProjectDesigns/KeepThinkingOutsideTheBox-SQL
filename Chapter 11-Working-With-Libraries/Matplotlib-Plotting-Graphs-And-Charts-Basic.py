# Import Matplotlib for plotting
import matplotlib.pyplot as plt

# Step 1: Create data for plotting
x = [1, 2, 3, 4, 5]
y = [2, 3, 5, 7, 11]

# Step 2: Create a line plot
plt.plot(x, y, marker='o')
plt.title('Line Plot')
plt.xlabel('X-axis')
plt.ylabel('Y-axis')
plt.show()