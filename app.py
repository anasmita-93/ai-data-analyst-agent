import pandas as pd
df = pd.read_csv("sales_data.csv")
#print(df)
#print(df.head())
#print(df.shape)
#print(df.columns)

print("Total Sales:", df['Sales'].sum())
print("Average Sales:", df['Sales'].mean())
print("Highest Sales:", df['Sales'].max())

print(df.groupby('Product')['Sales'].sum())