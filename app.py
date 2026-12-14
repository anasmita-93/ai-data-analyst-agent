import pandas as pd
df = pd.read_csv("sales_data.csv")
#print(df)
#print(df.head())
#print(df.shape)
#print(df.columns)

#print("Total Sales:", df['Sales'].sum())
#print("Average Sales:", df['Sales'].mean())
#print("Highest Sales:", df['Sales'].max())

#print(df.groupby('Product')['Sales'].sum())
#print(df.groupby("Region")["Sales"].sum())
#print(df.groupby("Region")["Sales"].mean())

print("--- Laptop ---")
print(df[df['Product'] == 'Laptop'])

print("--- 30000 se zyada wali Sale ---")
print(df[df['Sales'] > 30000])

print("--- North ki Sale ---")
print(df[df['Region'] == 'North'])

print(df[(df['Product'] == 'Laptop') & (df['Region'] == 'North')])