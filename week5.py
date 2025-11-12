import pandas as pd
import numpy as np
# 1. Create the DataFrame
data = {
    "Name": ["layla","Yousef","ilyas","omar","shahad"],
    "Department": ["IT","HR","Finance","IT","HR"],
    "Salary": [8900,2300,7100,9000,4500],
    "Years": [3,9,12,8,4]
}

df = pd.DataFrame(data)

# 2. Increase Salary by 10% where Years > 5
df["Salary"]=df["Salary"].astype(float)
mask = df["Years"] > 5
df.loc[mask, "Salary"] = df.loc[mask, "Salary"] * 1.10

# 3. Add Level column
df["Level"] = np.where(df["Years"] >= 5, "Senior", "Junior").astype(str)

# 4. Group by department and compute average salary
avg_salary = df.groupby("Department")["Salary"].mean()
print("Average Salary per Department:")
print(avg_salary)

df.to_csv("updated__salaries.csv", index=False)

