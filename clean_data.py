import pandas as pd

INPUT_FILE = "ApexPlanet_DataAnalytics_Dataset.xlsx"
OUTPUT_FILE = "cleaned_sales_dataset.csv"

df = pd.read_excel(INPUT_FILE, sheet_name="Sales_Dataset")
print("Original shape:", df.shape)
print("\nMissing values:\n", df.isna().sum())
print("Exact duplicate rows:", df.duplicated().sum())

clean = df.copy()
clean["Order_Date"] = pd.to_datetime(clean["Order_Date"], errors="coerce")
clean["Age"] = clean["Age"].fillna(clean["Age"].median())
clean["City"] = clean["City"].fillna("Unknown").astype(str).str.strip()

for col in ["Gender", "Product", "Category", "Customer_Name", "Order_ID", "Customer_ID"]:
    clean[col] = clean[col].astype("string").str.strip()

clean["Total_Sales"] = (clean["Quantity"] * clean["Unit_Price"]).round(2)

q1, q3 = clean["Total_Sales"].quantile([0.25, 0.75])
iqr = q3 - q1
lower_bound = q1 - 1.5 * iqr
upper_bound = q3 + 1.5 * iqr
clean["Sales_Outlier_Flag"] = (
    (clean["Total_Sales"] < lower_bound) |
    (clean["Total_Sales"] > upper_bound)
)

clean["Order_Date"] = clean["Order_Date"].dt.strftime("%Y-%m-%d")
clean.to_csv(OUTPUT_FILE, index=False)

print("\nCleaned shape:", clean.shape)
print("Remaining missing values:\n", clean.isna().sum())
print("Saved:", OUTPUT_FILE)
