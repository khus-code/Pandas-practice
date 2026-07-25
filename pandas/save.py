import pandas as pd
data={
"Name":['Ram','Shyam','Fhan'],
"Age":['Nagpur','Mumbai','Delhi'],
"city":['Nagpur','Mua','Delhi']
        
}
df=pd.DataFrame(data)
print(df)
df.to_csv("output.csv",index=False)