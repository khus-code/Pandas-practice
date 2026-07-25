import pandas as pd
data={
  "Name":['Ram','Shyam','Fhan'],
"Age":['Nagpur','Mumbai','Delhi'],
"city":['Nagpur','Mua','Delhi']
}
df=pd.DataFrame(data)
print("Sample Dataframe")
print(df)
print('Descriptive ')
print(df.describe)