import pandas as pd
df = pd.read_csv("sales_data.csv")
#print(df)
#print(df.head())
#print(df.shape)
#print(df.columns)

#print("Total Sales:", df['Sales'].sum())
#print("Average Sales:", df['Sales'].mean())
#print("Highest Sales:", df['Sales'].max())

print("--- Sale of Laptop ---")
print(df[df['Product'] == 'Laptop'])

print("--- Sale more than 30000  ---")
print(df[df['Sales'] > 30000])

print("--- Sale in North ---")
print(df[df['Region'] == 'North'])

print(df[(df['Product'] == 'Laptop') & (df['Region'] == 'North')])

# Sorting in Descending Order
print("Sorting in Descending Order\n",df.sort_values(by='Sales', ascending=False))

# Sorting in Ascending Order
print("Sorting in Ascending Order\n",df.sort_values(by='Sales', ascending=True))

print(df.sort_values(by='Sales', ascending=False).head(3))

#Using of GroupBy

#print(df.groupby('Product')['Sales'].sum())
#print(df.groupby("Region")["Sales"].sum())
#print(df.groupby("Region")["Sales"].mean())

print(df.groupby('Product')['Sales'].count())
print(df.groupby('Region')['Sales'].sum())

df.groupby('Product')['Sales'].sum().sort_values(ascending=False)