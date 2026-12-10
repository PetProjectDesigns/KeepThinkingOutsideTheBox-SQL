# Import Pandas
import pandas as pd

# Step 1: Creating a DataFrame
data = {'Name': ['Alice', 'Bob', 'Charlie', 'David'],
        'Age': [25, 30, 35, 22],
        'Salary': [70000, 80000, 120000, 65000]}
df = pd.DataFrame(data)

# Step 2: Filter the data
high_earners = df[df['Salary'] > 70000] # Filter for anyone earning more that 70000

# Step 3: Sort the data
sorted_df = df.sort_values(by='Age')

# Step 4: Print / display the results
print("High Earners:\n", high_earners)
print("Sorted DataFrame:\n", sorted_df)