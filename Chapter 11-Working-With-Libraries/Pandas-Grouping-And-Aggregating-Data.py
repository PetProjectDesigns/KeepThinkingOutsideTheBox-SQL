# Import Pandas
import pandas as pd

# Step 1: Creating a DataFrame
data = {'Department': ['HR', 'HR', 'IT', 'IT', 'Finance', 'Finance'],
        'Employee': ['Alice', 'Bob', 'Charlie', 'David', 'Eve', 'Frank'],
        'Salary': [70000, 80000, 120000, 65000, 90000, 110000]}
df = pd.DataFrame(data)

# Step 2: Group by department and calculate the mean salary
mean_salary_by_department = df.groupby('Department')['Salary'].mean() # Group by department and calculate the average

# Step 3: Print / display the results
print("Mean Salary by Department:\n", mean_salary_by_department)