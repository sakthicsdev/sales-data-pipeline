import pandas as pd

df = pd.read_csv("data/raw/sales_nov_2026.csv")

print(df)
print("Rows, Columns:", df.shape)
print(df.dtypes)