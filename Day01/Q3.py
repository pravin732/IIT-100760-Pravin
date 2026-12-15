import pandas as pd
df=pd.read_csv("Day01/Products.csv")
print("Product Details:")
print(df)
print("Total number of rows:", len(df))
above_500 = df[df["Price"] > 500]
print(above_500)
print("Average Price:", df["Price"].mean())
category = input("Enter category: ")
result = df[df["Category"].str.lower() == category.lower()]
print("Products in", category, "category:")
print(result)
print("Total quantity in stock:", df["Quantity"].sum())