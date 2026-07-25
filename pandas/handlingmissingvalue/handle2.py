import pandas as pd
data={
  "Name":['Ram',None,'Shyam','Ghanshyam','Dhanshyam','Aditi'],
  "Age":[28,None,34,22,30,20],
  "Salary":[50000,None,6000,7000,8000,1000],
  "performance score":[85,None,90,79,30,50]
}
df=pd.DataFrame(data)
print(df)
df['Age'].fillna(df['Age'].mean(),inplace=True)
print(df)