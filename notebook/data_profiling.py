
import pandas as pd

# Load retail dataset
df = pd.read_csv("data/retail-orders-raw.csv")

# Display first 5 records
print("----- First 5 Records -----")
print(df.head())

# Dataset information
print("\n----- Dataset Information -----")
df.info()

# Dataset shape
print("\n----- Dataset Shape -----")
print(df.shape)

# Column names
print("\n----- Column Names -----")
print(df.columns.tolist())

# Missing values
print("\n----- Missing Values -----")
print(df.isnull().sum())

# Duplicate records
print("\n----- Duplicate Records -----")
print(df.duplicated().sum())



# Detailed Data Inspection

print("\n----- Complete Retail Dataset -----")
print(df.to_string(index=False))

# Load Data Dictionary
dictionary = pd.read_csv("data/retail-data-dictionary.csv")

print("\n----- Retail Data Dictionary -----")
print(dictionary.to_string(index=False))

# Check data types
print("\n----- Data Types -----")
print(df.dtypes)

# Check unique values
print("\n----- Unique Values -----")

for column in df.columns:
    print(f"\n{column}:")
    print(df[column].unique())



# STEP 5: DATA QUALITY CHECKS

print("\n===== DATA QUALITY REPORT =====")

# 1. Completeness Check
print("\n1. COMPLETENESS CHECK")
print(df.isnull().sum())

# 2. Uniqueness Check
print("\n2. UNIQUENESS CHECK")
print("Duplicate Rows:", df.duplicated().sum())
print("Duplicate Order IDs:", df["order_id"].duplicated().sum())

# 3. Validity Check
print("\n3. VALIDITY CHECK")

# Quantity validation
quantity = pd.to_numeric(df["quantity"], errors="coerce")

print("Invalid Quantity:")
print(df[quantity.isna() | (quantity <= 0)])

# Discount validation
print("\nInvalid Discount:")
print(df[
    df["discount_pct"].notna() &
    ((df["discount_pct"] < 0) |
     (df["discount_pct"] > 100))
])

# Date validation: ISO format
print("\nInvalid Dates:")
date_check = pd.to_datetime(
    df["order_date"],
    format="%Y-%m-%d",
    errors="coerce"
)
print(df[date_check.isna()])

# 4. Consistency Check
print("\n4. CONSISTENCY CHECK")

print("Customer Segments:")
print(df["customer_segment"].value_counts())

print("\nPayment Status:")
print(df["payment_status"].value_counts())

# 5. Freshness Check
print("\n5. FRESHNESS CHECK")
print("Latest Valid Order Date:", date_check.max())
print("Today's Date:", pd.Timestamp.today().date())

print("\n===== DATA QUALITY CHECKS COMPLETED =====")




# STEP 6: DATA CLEANING

clean_df = df.copy()

# 1. Remove exact duplicate rows
clean_df = clean_df.drop_duplicates()

# 2. Standardize text columns
clean_df["customer_segment"] = (
    clean_df["customer_segment"].str.strip().str.title()
)

clean_df["city"] = clean_df["city"].str.strip()

clean_df["payment_status"] = (
    clean_df["payment_status"].str.strip().str.title()
)

clean_df["category"] = clean_df["category"].str.strip()

# 3. Convert quantity into numeric
clean_df["quantity"] = pd.to_numeric(
    clean_df["quantity"], errors="coerce"
)

# Replace negative and zero quantities
clean_df.loc[clean_df["quantity"] <= 0, "quantity"] = pd.NA

# 4. Validate discount
clean_df.loc[
    (clean_df["discount_pct"] < 0) |
    (clean_df["discount_pct"] > 100),
    "discount_pct"
] = pd.NA

# 5. Validate ISO dates
clean_df["order_date"] = pd.to_datetime(
    clean_df["order_date"],
    format="%Y-%m-%d",
    errors="coerce"
)

# 6. Save cleaned dataset
clean_df.to_csv(
    "output/retail-orders-cleaned.csv",
    index=False
)

print("\n----- CLEANING COMPLETED -----")
print(clean_df.to_string(index=False))

print("\nRemaining Missing Values:")
print(clean_df.isnull().sum())

print("\nCleaned Dataset Saved Successfully!")


# STEP 7: VERIFY CLEANED DATASET

clean_df = pd.read_csv("output/retail-orders-cleaned.csv")

print("\n----- CLEANED DATASET VERIFICATION -----")

print("\nDataset Shape:")
print(clean_df.shape)

print("\nMissing Values:")
print(clean_df.isnull().sum())

print("\nDuplicate Records:")
print(clean_df.duplicated().sum())

print("\nData Types:")
print(clean_df.dtypes)

print("\nVerification Completed!")