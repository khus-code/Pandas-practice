import pandas as pd

df_customer = pd.DataFrame(
    {"CustomerId": [1, 2, 3], "Name": ["Ramesh", "Suresh", "Kalpesh"]}
)

df_orders = pd.DataFrame(
    {"CustomerID": [1, 2, 4], "OrderAmount": [250, 450, 350]}
)

# Merge using left_on and right_on to handle the capitalization mismatch
df_merged = pd.merge(
    df_customer,
    df_orders,
    left_on="CustomerId",
    right_on="CustomerID",
    how="inner",
)

print("inner join")
print(df_merged)