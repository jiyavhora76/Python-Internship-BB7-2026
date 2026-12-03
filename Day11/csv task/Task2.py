import pandas as pd

df=pd.read_csv("C:/Users/Welcome/OneDrive/Documents/Python-Internship-BB7-2026/Day11/csv task/products.csv")

filtered_df=df[df['Price']>5000]

print(filtered_df)