# Import Pandas
import pandas as pd

# --- Step 1: Creating a DataFrame
data = {'Name': ['Alice', 'Bob', 'Charlie'],
        'Age': [25, 30, 35],
        'City': ['New York', 'Chicago', 'Los Angeles']}
df = pd.DataFrame(data)

# --- Step 2: Accessing and manipulating data in the DataFrame
mean_age = df['Age'].mean() # Calculates the average age
cities = df['City'].unique() # Makes sure all city names are unique

# Step 3: Print / display our results
print("DataFrame:\n", df)
# Outputs the entire data frame with index

print("\n Mean Age:", mean_age)
# Outputs the average of the ages

print("\n Unique Cities:", cities)
# Outputs all unique city names