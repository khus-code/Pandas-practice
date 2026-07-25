import pandas as pd
data={
  "Nmae":['Arun','Varun','Karan','Sarun'],
  "Age":[10,20,8,28],
  "Salary":[10000,20000,30000,48000]
}
df = pd.DataFrame(data)
grouped=df.groupby("Age")["Salary"].sum()
print(grouped)
