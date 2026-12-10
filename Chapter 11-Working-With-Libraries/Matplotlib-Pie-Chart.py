import matplotlib.pyplot as plt

# Step 1: Create data for plotting
labels = ['Apple', 'Banana', 'Cherry', 'Date']
sizes = [30, 25, 20, 25]

# Step 2: Create a pie chart
plt.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=140)
plt.title('Fruit Distribution')
plt.axis('equal')  # Equal aspect ratio ensures that pie is drawn as a circle.
plt.show()