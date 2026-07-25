# df["column name"].mean()
# df["column name"].sum()
# df["column name"].max()
import pandas as pd
data={
  "Nmae":['Arun','Varun','Karan'],
  "Age":[10,20,8],
  "Salary":[10000,20000,30000]
}
df=pd.DataFrame(data)
avg_salary=df['Salary'].mean()
print(avg_salary)