import pandas as pd
data={
  "Name":['Ram','Shyam','Ghanshyam','Dhanshyam','Aditi'],
  "Age":[28,34,22,30,20],
  "Salary":[50000,6000,7000,8000,1000],
  "performance score":[85,90,79,30,50]
}
df=pd.DataFrame(data)
print("Sample DataFrame")
print(df)
print("Names (Single column return series)")
name=df['Name']
print(name)
subset=df[["Name"],["Salary"]]
print("\mSubset with name and salary")
print(subset)
