import pandas as pd

# Load original Excel dataset
df = pd.read_excel(
    "data/raw/Online Retail.xlsx"
)

# Export to CSV
df.to_csv(
    "data/processed/sales_transactions.csv",
    index=False
)

print("Dataset successfully converted!")
print("Shape:", df.shape)
print(df.head())