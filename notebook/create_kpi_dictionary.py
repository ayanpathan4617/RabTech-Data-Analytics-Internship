
import pandas as pd
import os

# Create KPI Dictionary
kpis = [
    {
        "KPI Name": "Total Orders",
        "Definition": "Total number of unique orders",
        "Formula": "COUNT(DISTINCT order_id)",
        "Grain": "Order Level",
        "Filters": "Valid orders",
        "Owner": "Sales Team",
        "Refresh Frequency": "Daily"
    },
    {
        "KPI Name": "Total Revenue",
        "Definition": "Total net sales after discount",
        "Formula": "SUM(quantity * unit_price * (1 - discount_pct/100))",
        "Grain": "Order Level",
        "Filters": "Valid orders",
        "Owner": "Finance Team",
        "Refresh Frequency": "Daily"
    },
    {
        "KPI Name": "Total Quantity Sold",
        "Definition": "Total units sold",
        "Formula": "SUM(quantity)",
        "Grain": "Order Level",
        "Filters": "Valid positive quantities",
        "Owner": "Sales Team",
        "Refresh Frequency": "Daily"
    },
    {
        "KPI Name": "Average Order Value",
        "Definition": "Average net revenue per unique order",
        "Formula": "Total Revenue / Total Orders",
        "Grain": "Order Level",
        "Filters": "Valid orders",
        "Owner": "Finance Team",
        "Refresh Frequency": "Daily"
    },
    {
        "KPI Name": "Total Discount",
        "Definition": "Total monetary discount given",
        "Formula": "SUM(quantity * unit_price * discount_pct/100)",
        "Grain": "Order Level",
        "Filters": "Valid quantity and discount",
        "Owner": "Finance Team",
        "Refresh Frequency": "Daily"
    },
    {
        "KPI Name": "Paid Orders",
        "Definition": "Number of unique orders with paid status",
        "Formula": "COUNT(DISTINCT order_id WHERE payment_status = 'Paid')",
        "Grain": "Order Level",
        "Filters": "Payment Status = Paid",
        "Owner": "Finance Team",
        "Refresh Frequency": "Daily"
    },
    {
        "KPI Name": "Pending Orders",
        "Definition": "Number of unique orders with pending status",
        "Formula": "COUNT(DISTINCT order_id WHERE payment_status = 'Pending')",
        "Grain": "Order Level",
        "Filters": "Payment Status = Pending",
        "Owner": "Operations Team",
        "Refresh Frequency": "Daily"
    },
    {
        "KPI Name": "Refund Rate",
        "Definition": "Percentage of unique orders marked as refunded",
        "Formula": "Refunded Orders / Total Orders * 100",
        "Grain": "Order Level",
        "Filters": "Payment Status = Refunded",
        "Owner": "Finance Team",
        "Refresh Frequency": "Daily"
    }
]

# Convert to DataFrame
df = pd.DataFrame(kpis)

# Create output folder
os.makedirs("output", exist_ok=True)

# Export to Excel
file_path = "output/KPI_Dictionary.xlsx"

df.to_excel(file_path, index=False)

print("KPI Dictionary created successfully!")
print("Total KPIs:", len(df))
print("Saved at:", file_path)
