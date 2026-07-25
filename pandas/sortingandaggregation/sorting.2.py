# df.sort_values(by=["Age","Salary"],ascending=True,inplace=true)
import pandas as pd
data={
  "Nmae":['Arun','Varun','Karan'],
  "Age":[10,20,8],
  "Salary":[10000,20000,30000]
}
df=pd.DataFrame(data)
df.sort_values(by="Age",ascending=True,inplace=True)
print('Sorted Age BY Descending')
print(df)