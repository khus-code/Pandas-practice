import pandas as pd 
data={
  "Name":['Ram','Shyam','Ghanshyam','Dhanshyam','Aditi'],
  "Age":[28,34,22,30,20],
  "Salary":[50000,6000,7000,8000,1000],
  "performance score":[85,90,79,30,50]
}
df=pd.DataFrame(data)
high_salary=df[df['Salary']>50000]
print('Employess with salary>50000')
print(high_salary)
filtered=df[(df['Age']>30)&(df['Salary']>50000)]
print(f'Employee lis age > 30 + Salary>5000')
print(filtered)