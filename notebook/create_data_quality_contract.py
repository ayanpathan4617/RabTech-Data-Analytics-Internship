
import pandas as pd
import os

contract = [
    ["order_id", "String", "Yes", "Unique order ID",
     "Required and unique", "Reject duplicate or missing records"],

    ["order_date", "Date", "Yes", "YYYY-MM-DD",
     "Date between 2025-01-01 and today", "Convert invalid dates to missing and review"],

    ["customer_segment", "Category", "Yes",
     "Student, Fresher, Professional",
     "Normalize text and validate allowed values", "Standardize or flag invalid values"],

    ["city", "String", "Yes", "Non-empty city name",
     "Required non-empty text", "Flag missing city for correction"],

    ["category", "Category", "Yes",
     "Learning Kit, Course Access, Mentor Session",
     "Must match allowed categories", "Flag invalid category"],

    ["quantity", "Integer", "Yes", "Whole number greater than zero",
     "Quantity > 0", "Convert invalid values to missing and review"],

    ["unit_price", "Decimal", "Yes", "Non-negative INR amount",
     "Unit price >= 0", "Flag negative or invalid price"],

    ["discount_pct", "Decimal", "No", "0 to 100",
     "Between 0 and 100", "Flag invalid values; missing means zero only after justification"],

    ["payment_status", "Category", "Yes",
     "Paid, Pending, Failed, Refunded",
     "Normalize and validate allowed values", "Standardize or flag invalid values"]
]

columns = [
    "Column Name",
    "Expected Data Type",
    "Required",
    "Allowed Values / Format",
    "Validation Rule",
    "Action for Invalid Data"
]

df = pd.DataFrame(contract, columns=columns)

os.makedirs("output", exist_ok=True)

file_path = "output/Data_Quality_Contract.xlsx"
df.to_excel(file_path, index=False)

print("Data Quality Contract created successfully!")
print("File saved at:", file_path)
