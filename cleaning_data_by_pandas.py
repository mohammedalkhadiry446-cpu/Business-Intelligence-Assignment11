import pandas as pd
df = pd.read_csv("messy_ecommerce_sales_data.csv")

df.columns = df.columns.str.strip()

for col in df.select_dtypes(include="object").columns:
    df[col] = df[col].str.strip()

df["Category"] = df["Category"].str.title()
df["Category"] = df["Category"].replace("Electronic", "Electronics")

df["Product"] = df["Product"].str.title()

df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce")

df["Price"] = df["Price"].replace("four hundred", "400")
df["Price"] = df["Price"].str.replace("$", "", regex=False)
df["Price"] = pd.to_numeric(df["Price"], errors="coerce")

df["Total"] = pd.to_numeric(df["Total"], errors="coerce")



df["Order_Date"] = pd.to_datetime(
    df["Order_Date"], errors="coerce", format="mixed"
)

df = df.drop_duplicates()


print("Dataset Shape:")
print(df.shape)

print("\n  Missing Values :")
print(df.isnull().sum())

print("\n  Duplicate Rows :")
print(df.duplicated().sum())


df.to_csv("cleaned_ecommerce_pandas.csv", index=False)

print("\nData Cleaning Completed!")