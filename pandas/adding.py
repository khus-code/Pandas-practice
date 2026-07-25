import pandas as pd
data={
  "Name":['Ram','Shyam','Ghanshyam','Dhanshyam','Aditi'],
  "Age":[28,34,22,30,20],
  "Salary":[50000,6000,7000,8000,1000],
  "performance score":[85,90,79,30,50]
}
df=pd.DataFrame(data)
print(df)
df["Bonus"]=df['Salary']*0.1
print(df)
# add colmn using insert ()method
df.insert(0,"Employee ID",[10,20,30,40,50])
print(df)
df.loc[0,'Salary']=55000
print(df)