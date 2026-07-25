# df.sort_values(by="Column Name",True/False,inplace=True)
import pandas as pd
data={
  "Nmae":['Arun','Varun','Karan'],
  "Age":[10,20,8],
  "Salary":[10000,20000,30000]
}
df=pd.DataFrame(data)
df.sort_values(by="Age",ascending=False,inplace=True)
print('Sorted Age BY Descending')
print(df)