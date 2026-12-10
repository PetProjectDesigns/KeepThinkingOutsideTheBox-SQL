# Import Matplotlib for plotting
import matplotlib.pyplot as plt

# Step 1: Create data for plotting
categories = ['A', 'B', 'C', 'D']
values = [5, 7, 3, 8]

# Step 2: Create a bar chart
plt.bar(categories, values)
plt.title('Bar Chart')
plt.xlabel('Category')
plt.ylabel('Value')
plt.show()