import pandas as pd

df = pd.read_csv("capstone_shipments.csv")

print(df.head())
print(df.shape)
print(df.columns)

print("\n--- DATA TYPES ---")
df.info()

print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

print("\n--- DUPLICATE ROWS ---")
print(df.duplicated().sum())

print("\n--- SUMMARY STATISTICS ---")
print(df.describe())

print("\n--- WAREHOUSES ---")
print(df["Warehouse"].unique())

print("\n--- CARRIERS ---")
print(df["Carrier"].unique())

print("\n--- PRODUCT CATEGORIES ---")
print(df["Product Category"].unique())

# DATA CLEANING

# Standardize column names
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

print("\n--- CLEANED COLUMN NAMES ---")
print(df.columns)

# Remove duplicate rows
df = df.drop_duplicates()

print("\n--- SHAPE AFTER REMOVING DUPLICATES ---")
print(df.shape)

# Standardize carrier names
df["carrier"] = df["carrier"].str.strip()
df["carrier"] = df["carrier"].str.lower()
df["carrier"] = df["carrier"].str.replace(r"\s+", " ", regex=True)
df["carrier"] = df["carrier"].str.title()

print("\n--- CLEANED CARRIER NAMES ---")
print(df["carrier"].unique())

# Correct carrier spelling error
df["carrier"] = df["carrier"].replace(
    "Costal Express", "Coastal Express"
)
print("\n--- FINAL CARRIER NAMES ---")
print(df["carrier"].unique())

print("\n--- ORDER VALUE SAMPLE ---")
print(df["order_value"].head(20))

print("\n--- FREIGHT COST SAMPLE ---")
print(df["freight_cost"].head(20))

print("\n--- SHIP DATE SAMPLE ---")
print(df["ship_date"].head(20))

print("\n--- NUMERICAL SUMMARY ---")
print(df.describe().to_string())

print("\n--- REMAINING MISSING VALUES ---")
print(df.isnull().sum())

# Convert monetary values to numeric data
for col in ["order_value", "freight_cost"]:
    df[col] = df[col].str.replace("$", "", regex=False)
    df[col] = df[col].str.replace(",", "", regex=False)
    df[col] = pd.to_numeric(df[col], errors="coerce")

    # Convert shipment dates to datetime
df["ship_date"] = pd.to_datetime(
    df["ship_date"], format="mixed", errors="coerce"
)

# Inspect unusual shipment quantities
print("\n--- ZERO UNIT SHIPMENTS ---")
print(df[df["units"] == 0].to_string())

print("\n--- LARGEST SHIPMENTS ---")
print(df.nlargest(10, "units").to_string())

print("\n--- NEGATIVE ORDER VALUES ---")
print(df[df["order_value"] < 0].to_string())

print("\n--- NEGATIVE FREIGHT COSTS ---")
print(df[df["freight_cost"] < 0].to_string())

print("\n--- UPDATED DATA TYPES ---")
df.info()

print("\n--- UPDATED MISSING VALUES ---")
print(df.isnull().sum())

# Convert shipment dates
df["ship_date"] = pd.to_datetime(
    df["ship_date"], format="mixed", errors="coerce"
)

# Convert shipment dates and inspect invalid dates
original_dates = df["ship_date"].copy()

df["ship_date"] = pd.to_datetime(
    df["ship_date"], format="mixed", errors="coerce"
)

invalid_dates = original_dates.notna() & df["ship_date"].isna()

print("\n--- INVALID DATE VALUES ---")
print(original_dates[invalid_dates].value_counts())

print("\n--- DATA QUALITY SUMMARY ---")

print("Invalid dates:", invalid_dates.sum())
print("Zero units:", (df["units"] == 0).sum())
print("Units of 9999:", (df["units"] == 9999).sum())
print("Negative order values:", (df["order_value"] < 0).sum())
print("Negative freight costs:", (df["freight_cost"] < 0).sum())
print("Duplicate shipment IDs:", df["shipment_id"].duplicated().sum())

print("\n--- INVALID DATE FORMATS ---")
print(original_dates[invalid_dates].value_counts())

# FINAL DATA CLEANING

# Label missing warehouses
df["warehouse"] = df["warehouse"].fillna("Unknown")

# Flag questionable shipment quantities
df["invalid_units"] = df["units"].isin([0, 9999])

# Create a cleaned quantity column
df["clean_units"] = df["units"].where(~df["invalid_units"])

# Flag negative freight costs
df["freight_credit"] = df["freight_cost"] < 0

# Save cleaned dataset
df.to_csv("cleaned_shipments.csv", index=False)

# Verify cleaned dataset
print("\n--- FINAL DATASET ---")
print("Total shipments:", len(df))
print("Columns:", len(df.columns))
print(df.isnull().sum())