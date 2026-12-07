import pandas as pd

df = pd.read_csv("data/capstone_shipments.csv")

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
df.to_csv("data/cleaned_shipments.csv", index=False)

# Verify cleaned dataset
print("\n--- FINAL DATASET ---")
print("Total shipments:", len(df))
print("Columns:", len(df.columns))
print(df.isnull().sum())

# BUSINESS ANALYSIS

import matplotlib.pyplot as plt
import seaborn as sns

# Calculate delivery delay
df["delivery_delay"] = df["actual_days"] - df["promised_days"]

# Determine on-time delivery status
df["on_time"] = (
    df["actual_days"] <= df["promised_days"]
).astype("Float64").where(df["actual_days"].notna())

# Extract shipment month
df["month"] = df["ship_date"].dt.to_period("M")

# QUESTION 1: Carrier on-time delivery performance
carrier_performance = df.groupby("carrier")["on_time"].mean() * 100

carrier_performance = carrier_performance.sort_values(
    ascending=False
)

print("\n--- QUESTION 1: ON-TIME DELIVERY RATE ---")
print(carrier_performance.round(2))

# Visualization 1: On-time delivery by carrier

plt.figure(figsize=(10, 6))

carrier_performance.astype(float).plot(
    kind="bar",
    color="steelblue"
)

plt.title("On-Time Delivery Rate by Carrier")
plt.xlabel("Carrier")
plt.ylabel("On-Time Delivery Rate (%)")
plt.ylim(0, 100)
plt.xticks(rotation=15)
plt.tight_layout()

plt.savefig("charts/carrier_performance.png", dpi=300)
plt.close()

# QUESTION 2: Warehouse delivery performance

warehouse_performance = (
    df[df["warehouse"] != "Unknown"]
    .groupby("warehouse")["delivery_delay"]
    .mean()
    .sort_values(ascending=False)
)

print("\n--- QUESTION 2: AVERAGE DELIVERY DELAY ---")
print(warehouse_performance.round(2))

# Visualization 2: Average delivery delay by warehouse

plt.figure(figsize=(10, 6))

warehouse_performance.plot(
    kind="bar",
    color="steelblue"
)

plt.title("Average Delivery Delay by Warehouse")
plt.xlabel("Warehouse")
plt.ylabel("Average Delay (Days)")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig("charts/warehouse_performance.png", dpi=300)
plt.close()

# QUESTION 3: Average freight cost by carrier

carrier_cost = (
    df[df["freight_cost"] > 0]
    .groupby("carrier")["freight_cost"]
    .mean()
    .sort_values()
)

print("\n--- QUESTION 3: AVERAGE FREIGHT COST ---")
print(carrier_cost.round(2))

# Visualization 3: Average freight cost by carrier

plt.figure(figsize=(10, 6))

carrier_cost.plot(
    kind="bar",
    color="steelblue"
)

plt.title("Average Positive Freight Cost by Carrier")
plt.xlabel("Carrier")
plt.ylabel("Average Freight Cost ($)")
plt.xticks(rotation=15)
plt.tight_layout()

plt.savefig("charts/carrier_cost.png", dpi=300)
plt.close()

# QUESTION 4: Shipment quantity and freight cost

quantity_analysis = df[
    (df["clean_units"].notna()) &
    (df["freight_cost"] > 0)
]

correlation = quantity_analysis["clean_units"].corr(
    quantity_analysis["freight_cost"]
)

print("\n--- QUESTION 4: QUANTITY AND FREIGHT COST ---")
print("Correlation:", round(correlation, 3))
print("Shipments analyzed:", len(quantity_analysis))

# Visualization 4: Shipment quantity vs freight cost

plt.figure(figsize=(10, 6))

plt.scatter(
    quantity_analysis["clean_units"],
    quantity_analysis["freight_cost"],
    alpha=0.4,
    color="steelblue"
)

plt.title("Shipment Quantity vs. Freight Cost")
plt.xlabel("Units Shipped")
plt.ylabel("Freight Cost ($)")
plt.tight_layout()

plt.savefig("charts/quantity_vs_cost.png", dpi=300)
plt.close()

# QUESTION 5: Monthly delivery performance

monthly_performance = (
    df.groupby("month")["on_time"]
    .mean() * 100
)

monthly_performance = monthly_performance.sort_index()

print("\n--- QUESTION 5: MONTHLY DELIVERY PERFORMANCE ---")
print(monthly_performance.round(2))

print("Best month:", monthly_performance.idxmax())
print("Worst month:", monthly_performance.idxmin())

# Visualization 5: Monthly delivery performance

plt.figure(figsize=(12, 6))

plt.plot(
    monthly_performance.index.astype(str),
    monthly_performance.astype(float),
    marker="o",
    color="steelblue",
    linewidth=2
)

plt.title("Monthly On-Time Delivery Performance")
plt.xlabel("Month")
plt.ylabel("On-Time Delivery Rate (%)")
plt.ylim(0, 100)
plt.xticks(rotation=45)
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()

plt.savefig("charts/monthly_performance.png", dpi=300)
plt.close()