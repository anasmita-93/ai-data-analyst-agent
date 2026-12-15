import pandas as pd

file_name = input("Enter the file name: ") # sales_data.csv
df = pd.read_csv(file_name)

print("Columns List:", df.columns.tolist())

product = input("which Product you want to check? ") # Laptop / Phone

result = df[df['Product'] == product]
print(result)
print("Total Sales:", result['Sales'].sum())